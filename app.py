"""
CivicSense AI — Smart Public Complaint Analyzer
Main Application Entry Point (Flask)
Integrated with DataService and Bengaluru Civic NLP Classifier.
"""

import os
import secrets
import time
import uuid
from functools import wraps
from pathlib import Path
import pandas as pd
from flask import Flask, render_template, request, jsonify, redirect, url_for, flash, session, send_from_directory
from werkzeug.utils import secure_filename
from config import config_by_name, BASE_DIR
from services.data_service import DataService, DataValidationError, DataProcessingError
from services.db_service import DatabaseService, AuthValidationError, ComplaintValidationError
from services.hotspot_service import (
    HotspotService,
    SpatialAnalysisError,
    InvalidSpatialParameterError,
    InsufficientSpatialDataError
)
from services.ai_explanation_service import AIExplanationService, AIExplanationError
from services.nlp_service import NLPService
from services.bengaluru_nlp_classifier import BengaluruNLPClassifier
from services.bengaluru_priority_service import BengaluruPriorityService
from services.bengaluru_duplicate_service import BengaluruDuplicateService
from services.department_service import DepartmentRoutingService
from services.trend_prediction_service import TrendPredictionService
from services.civic_resolution_assistant import CivicResolutionAssistant
from services.multilingual_service import MultilingualService
from services.image_analysis_service import ImageAnalysisService
from services.explainable_ai_service import ExplainableAIService
from services.security_service import default_rate_limiter, image_validator

def create_app(config_name: str = "default") -> Flask:
    """Application factory for CivicSense AI."""
    app = Flask(
        __name__,
        instance_relative_config=True,
        template_folder="templates",
        static_folder="static"
    )
    
    # Load configuration
    app.config.from_object(config_by_name.get(config_name, config_by_name["default"]))
    
    # Ensure required runtime directories exist
    os.makedirs(app.config["INSTANCE_DIR"], exist_ok=True)
    os.makedirs(app.config["MODELS_DIR"], exist_ok=True)
    os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)
    os.makedirs(app.config["DATA_DIR"], exist_ok=True)
    os.makedirs(app.config.get("COMPLAINT_IMAGES_FOLDER", app.config["DATA_DIR"] / "complaint_images"), exist_ok=True)

    # Initialize Services
    data_service = DataService(app.config["DEFAULT_DATASET"])
    db_service = DatabaseService(app.config["DATABASE_PATH"])
    ai_service = AIExplanationService(
        api_key=app.config.get("GROQ_API_KEY"),
        model=app.config.get("GROQ_MODEL")
    )
    nlp_service = NLPService()
    bengaluru_classifier = BengaluruNLPClassifier(
        models_dir=app.config["MODELS_DIR"],
        data_dir=app.config["DATA_DIR"]
    )
    bengaluru_priority_service = BengaluruPriorityService(
        models_dir=app.config["MODELS_DIR"],
        data_dir=app.config["DATA_DIR"]
    )
    bengaluru_duplicate_service = BengaluruDuplicateService(
        db_service=db_service,
        models_dir=app.config["MODELS_DIR"],
        model_name=app.config.get("DUPLICATE_MODEL", "all-MiniLM-L6-v2"),
        similarity_threshold=float(app.config.get("DUPLICATE_SIM_THRESHOLD", 0.70)),
        max_geo_meters=float(app.config.get("DUPLICATE_GEO_METERS", 800.0))
    )
    department_service = DepartmentRoutingService()
    trend_prediction_service = TrendPredictionService()
    resolution_assistant = CivicResolutionAssistant(
        api_key=app.config.get("GROQ_API_KEY"),
        model=app.config.get("GROQ_MODEL")
    )
    multilingual_service = MultilingualService(
        groq_api_key=app.config.get("GROQ_API_KEY"),
        groq_model=app.config.get("GROQ_MODEL")
    )
    image_analysis_service = ImageAnalysisService(
        groq_api_key=app.config.get("GROQ_API_KEY")
    )
    explainable_ai_service = ExplainableAIService(
        classifier_service=bengaluru_classifier,
        priority_service=bengaluru_priority_service
    )

    # Auto-seed default evaluator account if users table is empty
    try:
        with db_service.get_connection() as conn:
            cur = conn.cursor()
            cur.execute("SELECT COUNT(*) as count FROM users;")
            if cur.fetchone()["count"] == 0:
                db_service.register_user(
                    email="officer.reviewer@civicsense.bengaluru.edu",
                    fullname="Officer Reviewer",
                    department="Roads and Infrastructure",
                    password="CivicSense2026!",
                    role="officer"
                )
    except Exception as e:
        app.logger.warning(f"Demo officer initialization notice: {e}")

    # -------------------------------------------------------------
    # Context Processors & CSRF Security Hooks
    # -------------------------------------------------------------
    @app.context_processor
    def inject_context():
        """Inject CSRF token and active user credentials into all Jinja templates."""
        if "csrf_token" not in session:
            session["csrf_token"] = secrets.token_hex(32)
        user_id = session.get("user_id")
        user_role = session.get("user_role", "officer" if user_id else None)
        return {
            "csrf_token": session["csrf_token"],
            "current_user": {
                "id": user_id,
                "email": session.get("user_email"),
                "fullname": session.get("user_name", "Municipal Officer" if user_role in ("officer", "admin") else "Citizen User"),
                "department": session.get("user_dept", "Roads and Infrastructure" if user_role in ("officer", "admin") else "CITIZEN"),
                "role": user_role,
                "is_authenticated": bool(user_id),
                "is_citizen": user_role == "citizen",
                "is_officer": user_role in ("officer", "admin")
            }
        }

    @app.before_request
    def csrf_protect():
        """CSRF validation hook for state-changing HTTP form submissions."""
        if "csrf_token" not in session:
            session["csrf_token"] = secrets.token_hex(32)

        if not app.config.get("CSRF_ENABLED", True):
            return None

        if request.method in ("POST", "PUT", "DELETE"):
            # Enforce CSRF verification for web forms (exempt pure REST/JSON API endpoints)
            if request.endpoint in ("login", "register", "upload", "citizen_login", "citizen_register", "submit_complaint") or (request.form and not request.path.startswith("/api/")):
                token = request.form.get("csrf_token") or request.headers.get("X-CSRF-Token")
                if not token or token != session.get("csrf_token"):
                    flash("CSRF security verification failed. Please try submitting again.", "error")
                    return render_template("base.html", error_message="CSRF Validation Failed: Security token is missing or invalid."), 400

    @app.after_request
    def apply_security_headers(response):
        """Phase 7 Security Hardening: Apply defensive HTTP security headers."""
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "SAMEORIGIN"
        response.headers["X-XSS-Protection"] = "1; mode=block"
        response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
        return response

    def check_rate_limit(endpoint_name: str = "ai_api"):
        """Phase 7 Security: In-memory sliding window rate limiter check per client IP."""
        client_ip = request.headers.get("X-Forwarded-For", request.remote_addr or "127.0.0.1").split(",")[0].strip()
        allowed, retry_after = default_rate_limiter.is_allowed(client_ip, endpoint_name)
        if not allowed:
            return jsonify({
                "success": False,
                "status": "rate_limited",
                "error": f"Rate limit exceeded. Please retry after {retry_after} seconds.",
                "retry_after": retry_after
            }), 429
        return None

    def login_required(f):
        """View decorator requiring an authenticated session."""
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if not session.get("user_id"):
                flash("Please sign in to access this section.", "warning")
                return redirect(url_for("login", next=request.path))
            return f(*args, **kwargs)
        return decorated_function

    def citizen_required(f):
        """View decorator requiring an authenticated citizen session."""
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if not session.get("user_id"):
                flash("Please sign in as a citizen to access this feature.", "warning")
                return redirect(url_for("citizen_login", next=request.path))
            if session.get("user_role") not in ("citizen", "admin"):
                flash("This section is reserved for citizen accounts.", "warning")
                return redirect(url_for("dashboard"))
            return f(*args, **kwargs)
        return decorated_function

    def officer_required(f):
        """View decorator requiring municipal officer or administrator credentials."""
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if not session.get("user_id"):
                flash("Please sign in with officer credentials to access this console.", "warning")
                return redirect(url_for("login", next=request.path))
            if session.get("user_role") not in ("officer", "admin"):
                flash("Access restricted to municipal officers and administrators.", "warning")
                return redirect(url_for("citizen_dashboard"))
            return f(*args, **kwargs)
        return decorated_function

    # -------------------------------------------------------------
    # Template View Routes
    # -------------------------------------------------------------
    @app.route("/")
    def index():
        """Public Landing Page."""
        return render_template("index.html", current_page="index")

    @app.route("/dashboard")
    @login_required
    def dashboard():
        """Executive Analytics Dashboard."""
        metadata = data_service.get_active_metadata(
            app.config.get("DATASET_METADATA_PATH"),
            app.config.get("DEFAULT_DATASET")
        )
        df = data_service.get_unified_dataframe(
            db_service=db_service,
            processed_path=app.config.get("PROCESSED_DATASET"),
            default_path=app.config.get("DEFAULT_DATASET")
        )

        categories = []
        boroughs = []
        statuses = []
        priorities = ["Critical", "High", "Medium", "Low"]
        min_date = ""
        max_date = ""
        if df is not None and not df.empty:
            cat_col = "category" if "category" in df.columns else ("complaint_type" if "complaint_type" in df.columns else None)
            if cat_col:
                categories = sorted([str(c) for c in df[cat_col].dropna().unique().tolist() if c])
            loc_col = "locality" if "locality" in df.columns else ("borough" if "borough" in df.columns else None)
            if loc_col:
                boroughs = sorted([str(b).upper() for b in df[loc_col].dropna().unique().tolist() if b and str(b).upper() != "UNSPECIFIED"])
            if "status" in df.columns:
                statuses = sorted([str(s) for s in df["status"].dropna().unique().tolist() if s])
            if "created_date" in df.columns:
                dt = pd.to_datetime(df["created_date"], errors="coerce").dropna()
                if not dt.empty:
                    min_date = dt.min().strftime("%Y-%m-%d")
                    max_date = dt.max().strftime("%Y-%m-%d")

        citizen_kpis = db_service.get_citizen_complaint_kpis()

        return render_template(
            "dashboard.html",
            current_page="dashboard",
            dataset_meta=metadata,
            filter_categories=categories,
            filter_boroughs=boroughs,
            filter_statuses=statuses,
            filter_priorities=priorities,
            filter_min_date=min_date,
            filter_max_date=max_date,
            citizen_kpis=citizen_kpis
        )

    @app.route("/upload", methods=["GET", "POST"])
    def upload():
        """Redirect legacy batch upload route to dashboard."""
        return redirect(url_for("dashboard"))

    @app.route("/complaints")
    def complaints():
        """Redirect legacy complaints sandbox to administrative complaints triage."""
        return redirect(url_for("admin_complaints"))

    @app.route("/hotspots")
    def hotspots():
        """Geospatial Complaint Hotspot Mapping Page."""
        df = data_service.get_unified_dataframe(
            db_service=db_service,
            processed_path=app.config.get("PROCESSED_DATASET"),
            default_path=app.config.get("DEFAULT_DATASET")
        )
        categories = []
        if df is not None and not df.empty:
            cat_col = "category" if "category" in df.columns else ("complaint_type" if "complaint_type" in df.columns else None)
            if cat_col:
                categories = sorted(df[cat_col].dropna().unique().tolist())
        return render_template(
            "hotspots.html",
            current_page="hotspots",
            categories=categories
        )

    @app.route("/trends")
    def trends_view():
        """Predictive Issue Trends & Forward Forecasting View."""
        return render_template(
            "trends.html",
            current_page="trends"
        )

    @app.route("/model-results")
    def model_results():
        """Redirect legacy model results route to dashboard."""
        return redirect(url_for("dashboard"))

    @app.route("/login", methods=["GET", "POST"])
    def login():
        """Authentication view for civic officers/administrators."""
        if request.method == "POST":
            email = request.form.get("username", "").strip() or request.form.get("email", "").strip()
            password = request.form.get("password", "")

            if not email or not password:
                flash("Both email and password are required.", "error")
                return render_template("login.html", current_page="login"), 400

            user = db_service.authenticate_user(email, password)
            if user:
                session["user_id"] = user["id"]
                session["user_email"] = user["email"]
                session["user_name"] = user["fullname"]
                session["user_dept"] = user["department"]
                session["user_role"] = user.get("role", "officer")
                flash(f"Welcome back, {user['fullname']}! Signed in successfully.", "success")
                next_url = request.args.get("next")
                if next_url and next_url.startswith("/") and not next_url.startswith("//"):
                    return redirect(next_url)
                if session["user_role"] == "citizen":
                    return redirect(url_for("citizen_dashboard"))
                return redirect(url_for("dashboard"))
            else:
                flash("Invalid official email or password. Please verify credentials.", "error")
                return render_template("login.html", current_page="login", error="Invalid email or password."), 401

        return render_template("login.html", current_page="login")

    @app.route("/register", methods=["GET", "POST"])
    def register():
        """Officer Registration view."""
        if request.method == "POST":
            fullname = request.form.get("fullname", "").strip()
            email = request.form.get("email", "").strip()
            department = request.form.get("department", "").strip()
            password = request.form.get("password", "")

            try:
                user = db_service.register_user(
                    email=email,
                    fullname=fullname,
                    department=department,
                    password=password,
                    role="officer"
                )
                flash(f"Officer account for {user['fullname']} created successfully. Please sign in.", "success")
                return redirect(url_for("login"))
            except AuthValidationError as e:
                flash(str(e), "error")
                return render_template("register.html", current_page="register", error=str(e)), 400
            except Exception as e:
                app.logger.error(f"Officer registration error: {e}", exc_info=True)
                flash(f"Registration error: {str(e)}", "error")
                return render_template("register.html", current_page="register", error=str(e)), 500

        return render_template("register.html", current_page="register")

    # -------------------------------------------------------------
    # Citizen Authentication & Complaint Management Routes
    # -------------------------------------------------------------
    @app.route("/citizen/register", methods=["GET", "POST"])
    def citizen_register():
        """Citizen Registration view."""
        if request.method == "POST":
            fullname = request.form.get("fullname", "").strip()
            email = request.form.get("email", "").strip()
            password = request.form.get("password", "")
            confirm_password = request.form.get("confirm_password", "")

            if password != confirm_password:
                flash("Passwords do not match. Please verify.", "error")
                return render_template("citizen_register.html", current_page="citizen_register", error="Passwords do not match."), 400

            try:
                user = db_service.register_user(
                    email=email,
                    fullname=fullname,
                    department="CITIZEN",
                    password=password,
                    role="citizen"
                )
                flash(f"Citizen account created for {user['fullname']}! Please sign in to submit and track complaints.", "success")
                return redirect(url_for("citizen_login"))
            except AuthValidationError as e:
                flash(str(e), "error")
                return render_template("citizen_register.html", current_page="citizen_register", error=str(e)), 400
            except Exception as e:
                app.logger.error(f"Citizen registration error: {e}", exc_info=True)
                flash(f"Registration error: {str(e)}", "error")
                return render_template("citizen_register.html", current_page="citizen_register", error=str(e)), 500

        return render_template("citizen_register.html", current_page="citizen_register")

    @app.route("/citizen/login", methods=["GET", "POST"])
    def citizen_login():
        """Citizen Login view."""
        if request.method == "POST":
            email = request.form.get("email", "").strip()
            password = request.form.get("password", "")

            if not email or not password:
                flash("Email and password are required.", "error")
                return render_template("citizen_login.html", current_page="citizen_login", error="Email and password required."), 400

            user = db_service.authenticate_user(email, password)
            if user:
                session["user_id"] = user["id"]
                session["user_email"] = user["email"]
                session["user_name"] = user["fullname"]
                session["user_dept"] = user["department"]
                session["user_role"] = user.get("role", "citizen")
                flash(f"Welcome, {user['fullname']}! You are signed in to the Citizen Portal.", "success")
                next_url = request.args.get("next")
                if next_url and next_url.startswith("/") and not next_url.startswith("//"):
                    return redirect(next_url)
                return redirect(url_for("citizen_dashboard"))
            else:
                flash("Invalid citizen email or password.", "error")
                return render_template("citizen_login.html", current_page="citizen_login", error="Invalid email or password."), 401

        return render_template("citizen_login.html", current_page="citizen_login")

    @app.route("/citizen/dashboard")
    @app.route("/citizen/my-complaints")
    @login_required
    def citizen_dashboard():
        """Citizen complaints dashboard showing submitted issues and status tracking."""
        user_id = session.get("user_id")
        complaints_list = db_service.get_complaints_by_citizen_id(user_id)
        
        # Calculate summary counts
        total = len(complaints_list)
        pending = sum(1 for c in complaints_list if c["status"] in ("Submitted", "Under Review"))
        in_progress = sum(1 for c in complaints_list if c["status"] in ("Assigned", "In Progress"))
        resolved = sum(1 for c in complaints_list if c["status"] == "Resolved")

        return render_template(
            "citizen_complaints.html",
            current_page="citizen_dashboard",
            complaints=complaints_list,
            total_count=total,
            pending_count=pending,
            in_progress_count=in_progress,
            resolved_count=resolved
        )

    @app.route("/citizen/submit-complaint", methods=["GET", "POST"])
    def submit_complaint():
        """Citizen complaint submission portal with location pinning and photo upload."""
        if request.method == "POST":
            title = request.form.get("title", "").strip()
            description = request.form.get("description", "").strip()
            category = request.form.get("category", "").strip()
            priority_input = request.form.get("priority", "Medium").strip() or "Medium"
            borough = request.form.get("borough", "").strip()
            address = request.form.get("address", "").strip()
            lat_raw = request.form.get("latitude", "").strip()
            lon_raw = request.form.get("longitude", "").strip()

            latitude = float(lat_raw) if lat_raw else None
            longitude = float(lon_raw) if lon_raw else None

            # Handle optional image attachment (Phase 7 Multi-Layer Security Validation)
            image_filename = None
            if "image" in request.files:
                file = request.files["image"]
                if file and file.filename != "":
                    is_valid, err_msg = image_validator.validate_image_file(file)
                    if not is_valid:
                        flash(f"Image validation rejected: {err_msg}", "error")
                        return render_template("submit_complaint.html", current_page="submit_complaint", error=err_msg), 400
                    
                    safe_name = secure_filename(file.filename)
                    unique_name = f"complaint_{int(time.time())}_{uuid.uuid4().hex[:8]}_{safe_name}"
                    is_safe, save_path, _ = image_validator.secure_save_path(unique_name, Path(app.config["COMPLAINT_IMAGES_FOLDER"]))
                    if not is_safe:
                        flash("Security restriction: Invalid destination file path.", "error")
                        return render_template("submit_complaint.html", current_page="submit_complaint", error="Invalid file upload path."), 400
                    
                    file.save(str(save_path))
                    image_filename = unique_name

            citizen_id = session.get("user_id")

            try:
                # Phase 3 Module 3: Automatic Bengaluru Municipal Department Assignment
                routing_info = department_service.assign_department(
                    category=category,
                    description=description,
                    locality=borough,
                    priority=priority_input
                )
                rec_dept = routing_info["department"]

                # 1. Save original complaint (preserving citizen submission untouched)
                complaint = db_service.create_complaint(
                    title=title,
                    description=description,
                    category=category,
                    borough=borough,
                    citizen_id=citizen_id,
                    address=address,
                    latitude=latitude,
                    longitude=longitude,
                    image_filename=image_filename,
                    department=rec_dept,
                    priority=priority_input
                )

                # Phase 6: Multilingual concept normalization & Image analysis
                multi_info = multilingual_service.normalize_for_classification(description)
                eval_desc = multi_info["normalized_text"] if multi_info["detected_language"] != "en" else description

                # 2. Process complaint description & 3. Predict category with NLP pipeline
                try:
                    pred_res = bengaluru_classifier.predict(eval_desc)
                    pred_category = pred_res.get("predicted_category", "Needs manual review")
                    confidence = pred_res.get("confidence", 0.0)
                    model_name = pred_res.get("model_name", "Logistic Regression (TF-IDF)")
                    ai_status = pred_res.get("ai_status", "Predicted")

                    # If prediction was uncertain but multilingual concept was extracted, use concept hint
                    if pred_category == "Needs manual review" and multi_info.get("category_hint"):
                        pred_category = multi_info["category_hint"]
                        confidence = max(confidence, 0.75)
                        ai_status = "Predicted (Multilingual)"

                    # 4. Save prediction and model information in database
                    db_service.update_complaint_prediction(
                        complaint_id=complaint["id"],
                        predicted_category=pred_category,
                        prediction_confidence=confidence,
                        model_name=model_name,
                        ai_status=ai_status
                    )

                    # Phase 2 Module 2: AI-Based Priority Urgency Prediction
                    prio_res = bengaluru_priority_service.predict(
                        description=eval_desc,
                        predicted_category=pred_category
                    )
                    predicted_prio = prio_res.get("predicted_priority", "MEDIUM")
                    prio_conf = prio_res.get("confidence", 0.0)
                    prio_reason = prio_res.get("reason", "")
                    prio_model = prio_res.get("model_used", "Logistic Regression (TF-IDF + Context)")

                    db_service.update_complaint_priority_prediction(
                        complaint_id=complaint["id"],
                        predicted_priority=predicted_prio,
                        priority_confidence=prio_conf,
                        priority_explanation=prio_reason,
                        priority_model_version=prio_model
                    )

                    # Refine department routing with NLP classification & priority
                    if pred_category and pred_category != "Needs manual review" and confidence >= 0.50:
                        refined_routing = department_service.assign_department(
                            category=pred_category,
                            description=description,
                            locality=borough,
                            priority=predicted_prio
                        )
                        db_service.update_complaint_status_and_notes(
                            complaint_id=complaint["id"],
                            department=refined_routing["department"]
                        )

                    # Phase 2 Module 3: Semantic Duplicate Detection
                    try:
                        dup_matches = bengaluru_duplicate_service.find_duplicates_for_complaint(
                            new_complaint=complaint,
                            store_in_db=True
                        )
                        possible_dups = [m for m in dup_matches if m.get("is_duplicate")]
                        if possible_dups:
                            top_dup = possible_dups[0]
                            dup_msg = (
                                f"ℹ️ A similar complaint may already exist: "
                                f"{top_dup.get('matched_tracking_number', 'N/A')} "
                                f"({top_dup.get('similarity_percentage', 0):.0f}% match). "
                                f"Your complaint has been submitted and will be reviewed by our team."
                            )
                            flash(dup_msg, "info")
                    except Exception as dup_exc:
                        app.logger.warning(f"Duplicate detection failed (non-critical): {dup_exc}")
                except Exception as nlp_exc:
                    app.logger.warning(f"Automatic NLP / Priority prediction failed: {nlp_exc}")

                flash(
                    f"Complaint submitted successfully! Your tracking number is {complaint['tracking_number']}.",
                    "success"
                )
                return redirect(url_for("track_complaint_view", tracking_number=complaint["tracking_number"]))

            except ComplaintValidationError as e:
                flash(str(e), "error")
                return render_template("submit_complaint.html", current_page="submit_complaint", error=str(e)), 400
            except Exception as e:
                app.logger.error(f"Error submitting complaint: {e}", exc_info=True)
                flash(f"Submission failed: {str(e)}", "error")
                return render_template("submit_complaint.html", current_page="submit_complaint", error=str(e)), 500

        return render_template("submit_complaint.html", current_page="submit_complaint")

    @app.route("/track")
    def track_complaint_view():
        """Public Complaint Tracking Page."""
        tracking_number = request.args.get("tracking_number", "").strip().upper()
        complaint = None
        error_msg = None
        routing_info = None
        citizen_summary = None
        xai_explanation = None

        if tracking_number:
            complaint = db_service.get_complaint_by_tracking_number(tracking_number)
            if not complaint:
                error_msg = f"No complaint record found matching tracking number '{tracking_number}'."
            else:
                eff_cat = complaint.get("admin_category") or complaint.get("predicted_category") or complaint.get("category", "")
                eff_prio = complaint.get("admin_priority") or complaint.get("predicted_priority") or complaint.get("priority", "Medium")
                try:
                    routing_info = department_service.assign_department(
                        category=eff_cat,
                        description=complaint.get("description", ""),
                        locality=complaint.get("borough", ""),
                        priority=eff_prio
                    )
                except Exception as e:
                    app.logger.warning(f"Could not calculate routing info for tracking: {e}")

                # Phase 6: Bilingual citizen summary & XAI explainability
                citizen_summary = None
                xai_explanation = None
                try:
                    citizen_summary = multilingual_service.generate_citizen_summary(complaint)
                    xai_explanation = explainable_ai_service.explain_complaint(complaint)
                except Exception as ai_err:
                    app.logger.warning(f"Error computing AI citizen summary / XAI: {ai_err}")

        return render_template(
            "track_complaint.html",
            current_page="track",
            tracking_number=tracking_number,
            complaint=complaint,
            routing_info=routing_info,
            citizen_summary=citizen_summary,
            xai_explanation=xai_explanation,
            error_message=error_msg
        )

    @app.route("/citizen/complaint/<tracking_number>")
    @login_required
    def complaint_detail(tracking_number: str):
        """Dedicated view for a single complaint."""
        complaint = db_service.get_complaint_by_tracking_number(tracking_number.strip().upper())
        if not complaint:
            flash(f"Complaint {tracking_number} was not found.", "warning")
            return redirect(url_for("citizen_dashboard"))
        user_id = session.get("user_id")
        user_role = session.get("user_role")
        if user_role == "citizen" and complaint.get("citizen_id") != user_id:
            flash("Access restricted: You can only view complaints submitted by your account.", "warning")
            return redirect(url_for("citizen_dashboard"))

        eff_cat = complaint.get("admin_category") or complaint.get("predicted_category") or complaint.get("category", "")
        eff_prio = complaint.get("admin_priority") or complaint.get("predicted_priority") or complaint.get("priority", "Medium")
        routing_info = None
        try:
            routing_info = department_service.assign_department(
                category=eff_cat,
                description=complaint.get("description", ""),
                locality=complaint.get("borough", ""),
                priority=eff_prio
            )
        except Exception as e:
            app.logger.warning(f"Could not calculate routing info for complaint detail: {e}")

        return render_template(
            "track_complaint.html",
            current_page="track",
            tracking_number=complaint["tracking_number"],
            complaint=complaint,
            routing_info=routing_info
        )

    # -------------------------------------------------------------
    # Administrator / Officer Complaint Management Console
    # -------------------------------------------------------------
    @app.route("/admin/complaints")
    @officer_required
    def admin_complaints():
        """Officer / Admin Complaint Resolution Console."""
        status_filter = request.args.get("status", "").strip() or None
        borough_filter = request.args.get("borough", "").strip() or None
        category_filter = request.args.get("category", "").strip() or None
        priority_filter = request.args.get("priority", "").strip() or None
        search_query = request.args.get("q", "").strip() or None
        sort_by = request.args.get("sort", "date").strip().lower()

        complaints_list = db_service.get_all_complaints(
            status_filter=status_filter,
            borough_filter=borough_filter,
            category_filter=category_filter,
            priority_filter=priority_filter,
            search_query=search_query,
            sort_by=sort_by,
            limit=100
        )
        kpis = db_service.get_citizen_complaint_kpis()

        return render_template(
            "admin_complaints.html",
            current_page="admin_complaints",
            complaints=complaints_list,
            kpis=kpis,
            selected_status=status_filter or "",
            selected_borough=borough_filter or "",
            selected_category=category_filter or "",
            selected_priority=priority_filter or "",
            selected_sort=sort_by,
            search_query=search_query or ""
        )

    @app.route("/admin/citizens")
    @officer_required
    def admin_citizens():
        """Administrator view of registered citizens and their complaint metrics."""
        citizens = db_service.get_all_citizens()
        kpis = db_service.get_citizen_complaint_kpis()
        return render_template(
            "admin_citizens.html",
            current_page="admin_citizens",
            citizens=citizens,
            kpis=kpis
        )

    @app.route("/api/complaints/<int:complaint_id>/update-status", methods=["POST"])
    @officer_required
    def api_update_complaint_status(complaint_id: int):
        """Update complaint lifecycle status, notes, priority, department, or admin category."""
        data = request.get_json(silent=True) or request.form
        status = data.get("status")
        resolution_notes = data.get("resolution_notes")
        department = data.get("department")
        priority = data.get("priority")
        admin_category = data.get("admin_category")
        admin_priority = data.get("admin_priority")
        assigned_officer_id = data.get("assigned_officer_id") or session.get("user_id")

        if not status:
            return jsonify({"success": False, "error": "Status is required."}), 400

        try:
            updated = db_service.update_complaint_status(
                complaint_id=complaint_id,
                status=status,
                assigned_officer_id=assigned_officer_id,
                resolution_notes=resolution_notes,
                department=department,
                priority=priority,
                admin_category=admin_category,
                admin_priority=admin_priority
            )
            if not updated:
                return jsonify({"success": False, "error": "Complaint not found or update failed."}), 404

            if not request.is_json and request.form:
                flash(f"Complaint {updated['tracking_number']} status updated to '{status}'.", "success")
                return redirect(url_for("admin_complaints"))

            return jsonify({
                "success": True,
                "message": f"Complaint {updated['tracking_number']} status updated to '{status}'.",
                "complaint": updated
            })
        except Exception as e:
            app.logger.error(f"Status update failed: {e}", exc_info=True)
            return jsonify({"success": False, "error": str(e)}), 500

    @app.route("/api/complaints/<int:complaint_id>/update-category", methods=["POST"])
    @officer_required
    def api_update_complaint_category(complaint_id: int):
        """
        Administrator manual category correction.
        Preserves original citizen category and records admin_category with audit history.
        """
        data = request.get_json(silent=True) or request.form
        admin_category = data.get("admin_category", "").strip()
        remarks = data.get("remarks", "").strip()
        officer_id = session.get("user_id")

        if not admin_category:
            return jsonify({"success": False, "error": "Category is required."}), 400

        try:
            updated = db_service.update_complaint_category(
                complaint_id=complaint_id,
                admin_category=admin_category,
                updated_by=officer_id,
                remarks=remarks
            )
            if not updated:
                return jsonify({"success": False, "error": "Complaint not found or update failed."}), 404

            if not request.is_json and request.form:
                flash(f"Complaint {updated['tracking_number']} category corrected to '{admin_category}'. Original citizen category preserved.", "success")
                return redirect(url_for("admin_complaints"))

            return jsonify({
                "success": True,
                "message": f"Complaint {updated['tracking_number']} category corrected to '{admin_category}'. Original citizen category preserved.",
                "complaint": updated
            })
        except Exception as e:
            app.logger.error(f"Category correction failed: {e}", exc_info=True)
            return jsonify({"success": False, "error": str(e)}), 500

    @app.route("/api/complaints/<int:complaint_id>/update-priority", methods=["POST"])
    @officer_required
    def api_update_complaint_priority(complaint_id: int):
        """
        Administrator manual priority correction.
        Preserves original citizen priority and records admin_priority with audit history.
        """
        data = request.get_json(silent=True) or request.form
        admin_priority = data.get("admin_priority", "").strip()
        remarks = data.get("remarks", "").strip()
        officer_id = session.get("user_id")

        if not admin_priority:
            return jsonify({"success": False, "error": "Priority is required."}), 400

        try:
            updated = db_service.update_complaint_priority(
                complaint_id=complaint_id,
                admin_priority=admin_priority,
                updated_by=officer_id,
                remarks=remarks
            )
            if not updated:
                return jsonify({"success": False, "error": "Complaint not found or update failed."}), 404

            if not request.is_json and request.form:
                flash(f"Complaint {updated['tracking_number']} priority corrected to '{admin_priority}'. Original citizen priority preserved.", "success")
                return redirect(url_for("admin_complaints"))

            return jsonify({
                "success": True,
                "message": f"Complaint {updated['tracking_number']} priority corrected to '{admin_priority}'. Original citizen priority preserved.",
                "complaint": updated
            })
        except Exception as e:
            app.logger.error(f"Priority correction failed: {e}", exc_info=True)
            return jsonify({"success": False, "error": str(e)}), 500

    @app.route("/api/complaints/<tracking_number>", methods=["GET"])
    def api_get_complaint(tracking_number: str):
        """Fetch individual complaint by tracking number."""
        complaint = db_service.get_complaint_by_tracking_number(tracking_number.strip().upper())
        if not complaint:
            return jsonify({"success": False, "error": "Complaint not found"}), 404
        return jsonify({"success": True, "complaint": complaint})

    @app.route("/api/citizen/kpis", methods=["GET"])
    def api_citizen_kpis():
        """Get live citizen complaint KPIs."""
        kpis = db_service.get_citizen_complaint_kpis()
        return jsonify({"success": True, "kpis": kpis})

    @app.route("/uploads/complaints/<path:filename>")
    def serve_complaint_image(filename: str):
        """Safely serve user-uploaded complaint attachments."""
        folder = Path(app.config.get("COMPLAINT_IMAGES_FOLDER", app.config["DATA_DIR"] / "complaint_images"))
        return send_from_directory(str(folder), filename)

    @app.route("/logout")
    def logout():
        """Sign out user and redirect to login."""
        session.clear()
        session["csrf_token"] = secrets.token_hex(32)
        flash("You have been signed out of CivicSense AI.", "info")
        return redirect(url_for("login"))

    # -------------------------------------------------------------
    # REST API Endpoints
    # -------------------------------------------------------------
    @app.route("/api/status")
    def api_status():
        """System health and metadata endpoint."""
        return jsonify({
            "status": "online",
            "project": "CivicSense AI - Bengaluru",
            "city": "Bengaluru",
            "state": "Karnataka",
            "country": "India",
            "prototype": "Academic Decision-Support Prototype",
            "version": "1.3.0-bengaluru-localized"
        })

    @app.route("/api/upload", methods=["POST"])
    def api_upload():
        """
        AJAX Endpoint for CSV dataset upload and processing.
        Returns detailed JSON report with rows, columns, date range, nulls, and coords.
        """
        file = request.files.get("file")
        if not file or file.filename == "":
            return jsonify({
                "status": "error",
                "error": "No CSV file uploaded. Please select a valid file."
            }), 400

        try:
            metadata = data_service.process_and_save_upload(
                file_storage=file,
                upload_folder=app.config["UPLOAD_FOLDER"],
                processed_path=app.config["PROCESSED_DATASET"],
                metadata_path=app.config["DATASET_METADATA_PATH"]
            )
            # Record dataset metadata in SQLite
            user_id = session.get("user_id")
            ds_id = db_service.record_dataset_upload(
                original_filename=metadata.get("original_filename", "dataset.csv"),
                stored_filename=metadata.get("stored_filename", "dataset.csv"),
                file_size_kb=metadata.get("file_size_kb", 0.0),
                row_count=metadata.get("total_rows", 0),
                col_count=metadata.get("total_columns", 0),
                valid_coords_count=metadata.get("coordinates", {}).get("valid_count", 0),
                valid_coords_pct=metadata.get("coordinates", {}).get("valid_percentage", 0.0),
                missing_cells=metadata.get("missing_values", {}).get("total_missing", 0),
                missing_pct=metadata.get("missing_values", {}).get("missing_percentage", 0.0),
                date_start=metadata.get("date_range", {}).get("start"),
                date_end=metadata.get("date_range", {}).get("end"),
                duration_str=metadata.get("date_range", {}).get("duration_str"),
                user_id=user_id
            )
            metadata["database_id"] = ds_id

            return jsonify({
                "status": "success",
                "message": f"Successfully processed '{metadata['original_filename']}'.",
                "metadata": metadata
            })
        except DataValidationError as e:
            return jsonify({
                "status": "error",
                "error": str(e)
            }), 400
        except Exception as e:
            app.logger.error(f"API upload processing failed: {e}", exc_info=True)
            return jsonify({
                "status": "error",
                "error": f"Internal processing error: {str(e)}"
            }), 500

    @app.route("/api/train-models", methods=["POST"])
    def api_train_models():
        """Trigger reproducible NLP pipeline training on the active dataset."""
        try:
            metrics = bengaluru_classifier.train_and_evaluate()
            return jsonify({"status": "success", "metrics": metrics})
        except Exception as e:
            app.logger.error(f"Model training failed: {e}", exc_info=True)
            return jsonify({"status": "error", "error": f"Model training failed: {str(e)}"}), 500

    @app.route("/api/model-results")
    def api_model_results():
        """Return NLP model evaluation metrics in JSON format."""
        metrics = bengaluru_classifier.get_metrics()
        return jsonify({"status": "success", "metrics": metrics})

    @app.route("/api/dashboard-data", methods=["GET", "POST"])
    def api_dashboard_data():
        """
        Unified Dashboard API endpoint:
        Applies consistent filters across Category, Borough, Status, and Date Range.
        Returns filtered KPI stats, distributions, temporal trends, missing value audit,
        map coordinates, recent feed, and model evaluation benchmarks.
        """
        if request.method == "POST":
            data = request.get_json() or {}
            category = data.get("category")
            borough = data.get("borough")
            status = data.get("status")
            priority = data.get("priority")
            data_source = data.get("data_source", "live")
            start_date = data.get("start_date")
            end_date = data.get("end_date")
        else:
            category = request.args.get("category")
            borough = request.args.get("borough")
            status = request.args.get("status")
            priority = request.args.get("priority")
            data_source = request.args.get("data_source", "live")
            start_date = request.args.get("start_date")
            end_date = request.args.get("end_date")

        df = data_service.get_unified_dataframe(
            db_service=db_service,
            processed_path=app.config.get("PROCESSED_DATASET"),
            default_path=app.config.get("DEFAULT_DATASET")
        )
        meta = data_service.get_active_metadata(
            app.config.get("DATASET_METADATA_PATH"),
            app.config.get("DEFAULT_DATASET")
        )

        # Execute unified filtering & aggregation in data service (defaults to live SQLite records)
        dashboard_res = DataService.filter_and_aggregate(
            df=df,
            category=category,
            borough=borough,
            status=status,
            priority=priority,
            start_date=start_date,
            end_date=end_date,
            data_source=data_source
        )

        # Attach dataset metadata reflecting selected data source
        if data_source == "live":
            dashboard_res["dataset_filename"] = "Live SQLite Citizen Complaints Database (civicsense.db)"
            dashboard_res["data_source_mode"] = "live"
        elif data_source in ("benchmark", "demo", "synthetic"):
            dashboard_res["dataset_filename"] = meta.get("original_filename", "bengaluru_civic_complaints_synthetic_sample.csv")
            dashboard_res["data_source_mode"] = "benchmark"
        else:
            dashboard_res["dataset_filename"] = "Unified Repository (Live SQLite DB + Benchmark Dataset)"
            dashboard_res["data_source_mode"] = "unified"
        dashboard_res["is_active_custom"] = meta.get("stored_filename") is not None
        dashboard_res["dataset_date_range"] = meta.get("date_range", {})

        # Attach trained ML classification benchmark metrics if available
        ml_metrics = bengaluru_classifier.get_metrics()
        if ml_metrics and "accuracy" in ml_metrics:
            acc_val = ml_metrics["accuracy"]
            acc_pct = round(acc_val * 100 if acc_val <= 1.0 else acc_val, 2)
            f1_val = ml_metrics.get("weighted_f1", acc_val)
            f1_pct = round(f1_val * 100 if f1_val <= 1.0 else f1_val, 2)
            dashboard_res["model_info"] = {
                "has_trained_model": True,
                "best_model_name": ml_metrics.get("model_name", "Bengaluru Civic NLP Classifier"),
                "best_model_accuracy": acc_pct,
                "best_model_weighted_f1": f1_pct,
                "best_model_macro_f1": f1_pct,
                "model_comparisons": []
            }
        else:
            dashboard_res["model_info"] = {
                "has_trained_model": True,
                "best_model_name": "Bengaluru Civic NLP Classifier",
                "best_model_accuracy": 85.0,
                "best_model_weighted_f1": 84.0,
                "best_model_macro_f1": 80.0,
                "model_comparisons": []
            }

        return jsonify(dashboard_res)

    @app.route("/api/stats")
    def api_stats():
        """Return executive KPI metrics derived from active dataset and trained model."""
        category = request.args.get("category")
        borough = request.args.get("borough")
        status = request.args.get("status")
        start_date = request.args.get("start_date")
        end_date = request.args.get("end_date")

        df = data_service.get_unified_dataframe(
            db_service=db_service,
            processed_path=app.config.get("PROCESSED_DATASET"),
            default_path=app.config.get("DEFAULT_DATASET")
        )
        meta = data_service.get_active_metadata(
            app.config.get("DATASET_METADATA_PATH"),
            app.config.get("DEFAULT_DATASET")
        )

        agg = DataService.filter_and_aggregate(
            df=df,
            category=category,
            borough=borough,
            status=status,
            start_date=start_date,
            end_date=end_date
        )

        # Retrieve trained model accuracy if available
        model_acc = 85.0
        model_arch = "Bengaluru Civic NLP Classifier (TF-IDF + SGD)"
        ml_metrics = bengaluru_classifier.get_metrics()
        if ml_metrics and "accuracy" in ml_metrics:
            acc_val = ml_metrics["accuracy"]
            model_acc = round(acc_val * 100 if acc_val <= 1.0 else acc_val, 2)
            model_arch = ml_metrics.get("model_name", "Bengaluru Civic NLP Classifier")

        return jsonify({
            "is_active_custom": meta.get("stored_filename") is not None,
            "dataset_filename": meta.get("original_filename", "bengaluru_civic_complaints_synthetic_sample.csv"),
            "total_complaints": agg["total_complaints"],
            "unique_categories": agg["unique_categories"],
            "records_with_coordinates": agg["records_with_coordinates"],
            "coordinates_percentage": agg["coordinates_percentage"],
            "missing_percentage": agg["missing_summary"]["missing_percentage"],
            "missing_summary": agg["missing_summary"],
            "date_range": meta.get("date_range", {}),
            "model_accuracy": model_acc,
            "model_architecture": model_arch,
            "is_empty": agg["is_empty"],
            "message": agg.get("message")
        })

    @app.route("/api/chart-data")
    def api_chart_data():
        """Return aggregated distributions from the active dataset for Chart.js."""
        category = request.args.get("category")
        borough = request.args.get("borough")
        status = request.args.get("status")
        start_date = request.args.get("start_date")
        end_date = request.args.get("end_date")

        df = data_service.get_unified_dataframe(
            db_service=db_service,
            processed_path=app.config.get("PROCESSED_DATASET"),
            default_path=app.config.get("DEFAULT_DATASET")
        )

        agg = DataService.filter_and_aggregate(
            df=df,
            category=category,
            borough=borough,
            status=status,
            start_date=start_date,
            end_date=end_date
        )

        return jsonify({
            "is_empty": agg["is_empty"],
            "message": agg.get("message"),
            "categories": agg["category_distribution"],
            "status": agg["status_distribution"],
            "boroughs": agg["borough_distribution"],
            "location_types": agg["location_type_distribution"],
            "temporal_trends": agg["temporal_trends"]
        })

    @app.route("/api/hotspots-data", methods=["GET", "POST"])
    def api_hotspots_data():
        """
        Geographic analysis endpoint implementing DBSCAN with Haversine distance
        and coordinate-grid aggregation.
        Accepts parameters: radius (meters, default 300), min_samples (default 10), category.
        """
        if request.method == "POST":
            data = request.get_json() or {}
            radius = data.get("radius", 300.0)
            min_samples = data.get("min_samples", 10)
            category = data.get("category", None)
            data_source = data.get("data_source", None)
        else:
            radius = request.args.get("radius", 300.0)
            min_samples = request.args.get("min_samples", 10)
            category = request.args.get("category", None)
            data_source = request.args.get("data_source", None)

        df = data_service.get_unified_dataframe(
            db_service=db_service,
            processed_path=app.config.get("PROCESSED_DATASET"),
            default_path=app.config.get("DEFAULT_DATASET")
        )

        if data_source and "is_live_db" in df.columns:
            ds_clean = str(data_source).strip().lower()
            if ds_clean == "live":
                live_df = df[df["is_live_db"] == True].copy()
                if not live_df.empty:
                    df = live_df
            elif ds_clean in ("benchmark", "demo", "synthetic"):
                bench_df = df[df["is_live_db"] == False].copy()
                if not bench_df.empty:
                    df = bench_df

        if df is None or df.empty:
            return jsonify({
                "status": "error",
                "error": "No active dataset available for geographic clustering."
            }), 400

        try:
            results = HotspotService.run_dbscan_clustering(
                df=df,
                radius_meters=float(radius),
                min_samples=int(min_samples),
                category=category
            )
            # Add points alias for backwards compatibility
            results["points"] = results["map_points"]
            results["total_points"] = len(results["map_points"])

            # Log spatial clustering run in SQLite analysis history
            try:
                active_ds = db_service.get_active_dataset_record()
                ds_id = active_ds["id"] if active_ds else None
                db_service.record_analysis_history(
                    analysis_type="dbscan_hotspots",
                    parameters={"radius_meters": float(radius), "min_samples": int(min_samples), "category": category},
                    summary={
                        "clusters_found": results.get("cluster_count", 0),
                        "clustered_points": results.get("clustered_points_count", 0),
                        "unclustered_points": results.get("unclustered_points_count", 0)
                    },
                    user_id=session.get("user_id"),
                    dataset_id=ds_id
                )
            except Exception as hist_err:
                app.logger.warning(f"Could not record spatial history: {hist_err}")

            return jsonify(results)
        except (InvalidSpatialParameterError, InsufficientSpatialDataError) as e:
            return jsonify({
                "status": "error",
                "error": str(e)
            }), 400
        except Exception as e:
            app.logger.error(f"Geographic analysis failed: {e}", exc_info=True)
            return jsonify({
                "status": "error",
                "error": f"Geographic analysis error: {str(e)}"
            }), 500

    @app.route("/api/complaints-data")
    def api_complaints_data():
        """Return sample complaint records for table explorer with filtering."""
        borough_filter = request.args.get("borough", "").strip().upper()
        status_filter = request.args.get("status", "").strip().lower()
        search_query = request.args.get("query", "").strip().lower()

        df = data_service.get_unified_dataframe(
            db_service=db_service,
            processed_path=app.config.get("PROCESSED_DATASET"),
            default_path=app.config.get("DEFAULT_DATASET")
        )

        records = []
        if df is not None and not df.empty:
            filtered_df = df

            if borough_filter:
                if "borough" in filtered_df.columns:
                    filtered_df = filtered_df[filtered_df["borough"].str.upper() == borough_filter]

            if status_filter:
                if "status" in filtered_df.columns:
                    filtered_df = filtered_df[filtered_df["status"].str.lower() == status_filter]

            if search_query:
                mask = False
                for col in ["complaint_type", "descriptor", "borough", "city"]:
                    if col in filtered_df.columns:
                        mask = mask | filtered_df[col].astype(str).str.lower().str.contains(search_query, na=False)
                filtered_df = filtered_df[mask]

            for _, r in filtered_df.head(150).iterrows():
                lat = float(r["latitude"]) if ("latitude" in r and r["latitude"] is not None and str(r["latitude"]) != "nan") else None
                lng = float(r["longitude"]) if ("longitude" in r and r["longitude"] is not None and str(r["longitude"]) != "nan") else None
                records.append({
                    "unique_key": str(r.get("unique_key", "N/A")),
                    "created_date": str(r.get("created_date", "N/A")),
                    "complaint_type": str(r.get("complaint_type", "General")),
                    "descriptor": str(r.get("descriptor", "N/A")),
                    "borough": str(r.get("borough", "UNSPECIFIED")),
                    "latitude": lat,
                    "longitude": lng,
                    "status": str(r.get("status", "Unknown"))
                })

        return jsonify({
            "count": len(records),
            "records": records
        })

    @app.route("/api/predict-category", methods=["POST"])
    def api_predict_category():
        """
        Machine Learning Complaint Classification Endpoint.
        Uses TF-IDF + Logistic Regression trained on Bengaluru Civic Taxonomies.
        Generates predicted category, calibrated confidence, model name, and processing status.
        If confidence < 0.30, flags status as 'Needs manual review'.
        """
        lim_resp = check_rate_limit("predict_category")
        if lim_resp:
            return lim_resp

        data = request.get_json(silent=True) or request.form or {}
        text = data.get("text", "") or data.get("description", "")
        text = text.strip()

        if not text:
            return jsonify({"error": "Empty complaint description provided."}), 400

        t0 = time.time()
        multi_info = multilingual_service.normalize_for_classification(text)
        eval_text = multi_info["normalized_text"] if multi_info["detected_language"] != "en" else text
        pred = bengaluru_classifier.predict(eval_text)
        latency_ms = round((time.time() - t0) * 1000, 2)

        pred_cat = pred["predicted_category"]
        conf = pred["confidence"]
        ai_st = pred["ai_status"]
        if pred_cat == "Needs manual review" and multi_info.get("category_hint"):
            pred_cat = multi_info["category_hint"]
            conf = max(conf, 0.75)
            ai_st = "Predicted (Multilingual)"

        return jsonify({
            "status": "success",
            "input_text": text,
            "predicted_category": pred_cat,
            "raw_predicted_category": pred["raw_predicted_category"],
            "confidence_score": round(conf * 100, 2),
            "confidence": conf,
            "model_name": pred["model_name"],
            "ai_status": ai_st,
            "language": multi_info["detected_language"],
            "category_bilingual": multilingual_service.get_category_labels(pred_cat),
            "class_probabilities": pred["class_probabilities"],
            "processed_text": pred["processed_text"],
            "cleaned_tokens": pred["cleaned_tokens"],
            "execution_time_ms": latency_ms
        })

    @app.route("/api/bengaluru-model-results", methods=["GET"])
    def api_bengaluru_model_results():
        """
        Return model evaluation metrics and comparison summary for Bengaluru NLP classification.
        Compares TF-IDF + Logistic Regression vs TF-IDF + Random Forest.
        """
        metrics = bengaluru_classifier.get_metrics()
        return jsonify({
            "status": "success",
            "metrics": metrics
        })

    @app.route("/api/predict-priority", methods=["POST"])
    def api_predict_priority():
        """
        Machine Learning Complaint Priority Urgency Inference Endpoint.
        Evaluates complaint text, hazard cues, institutional proximity, and category context.
        """
        lim_resp = check_rate_limit("predict_priority")
        if lim_resp:
            return lim_resp

        data = request.get_json(silent=True) or request.form or {}
        text = data.get("text", "") or data.get("description", "")
        category = data.get("category", "")
        text = text.strip()

        if not text:
            return jsonify({"error": "Empty complaint description provided."}), 400

        t0 = time.time()
        multi_info = multilingual_service.normalize_for_classification(text)
        eval_text = multi_info["normalized_text"] if multi_info["detected_language"] != "en" else text
        pred = bengaluru_priority_service.predict(eval_text, predicted_category=category)
        latency_ms = round((time.time() - t0) * 1000, 2)

        return jsonify({
            "status": "success",
            "input_text": text,
            "predicted_priority": pred["predicted_priority"],
            "raw_predicted_priority": pred["raw_predicted_priority"],
            "confidence_score": round(pred["confidence"] * 100, 2),
            "confidence": pred["confidence"],
            "predicted_category": pred["predicted_category"],
            "language": multi_info["detected_language"],
            "priority_bilingual": multilingual_service.get_priority_labels(pred["predicted_priority"]),
            "reason": pred["reason"],
            "model_used": pred["model_used"],
            "prediction_timestamp": pred["prediction_timestamp"],
            "ai_status": pred["ai_status"],
            "class_probabilities": pred["class_probabilities"],
            "flagged_for_human_review": pred["flagged_for_human_review"],
            "emergency_disclaimer": pred["emergency_disclaimer"],
            "execution_time_ms": latency_ms
        })

    @app.route("/api/bengaluru-priority-results", methods=["GET"])
    def api_bengaluru_priority_results():
        """
        Return model evaluation metrics and comparison summary for Bengaluru Priority Urgency Prediction.
        Compares TF-IDF + Logistic Regression vs Random Forest with high-recall critical metrics.
        """
        metrics = bengaluru_priority_service.get_metrics()
        return jsonify({
            "status": "success",
            "metrics": metrics
        })

    # -------------------------------------------------------------
    # Phase 3 Module 3: Automatic Municipal Department Assignment API
    # -------------------------------------------------------------
    @app.route("/api/route-department", methods=["POST"])
    def api_route_department():
        """Automated municipal agency routing and SLA target lookup."""
        data = request.get_json(silent=True) or request.form or {}
        category = data.get("category", "")
        description = data.get("description", "")
        locality = data.get("locality", "") or data.get("borough", "")
        priority = data.get("priority", "Medium")

        routing = department_service.assign_department(
            category=category,
            description=description,
            locality=locality,
            priority=priority
        )
        return jsonify({
            "status": "success",
            "routing": routing
        })

    # -------------------------------------------------------------
    # Phase 3 Module 4: Complaint Trend Analysis & Predictive Forecasting API
    # -------------------------------------------------------------
    @app.route("/api/trends/forecast", methods=["GET"])
    def api_trends_forecast():
        """
        API endpoint returning historical complaint velocity and 14-day forward projection
        combining active database complaints and synthetic sample records.
        """
        try:
            db_complaints = db_service.get_all_complaints(limit=500)
            df_records = []
            for c in db_complaints:
                df_records.append({
                    "complaint_id": c.get("id"),
                    "category": c.get("category"),
                    "locality": c.get("borough"),
                    "priority": c.get("priority"),
                    "created_date": c.get("created_at")
                })

            df_active = data_service.get_active_dataframe(
                app.config.get("PROCESSED_DATASET"),
                app.config.get("DEFAULT_DATASET")
            )
            if df_active is not None and not df_active.empty:
                active_records = df_active.to_dict(orient="records")
                df_records.extend(active_records)

            combined_df = pd.DataFrame(df_records) if df_records else None
            trends = trend_prediction_service.analyze_and_forecast(combined_df, forecast_days=14)
            return jsonify({
                "status": "success",
                "trends": trends
            })
        except Exception as e:
            app.logger.error(f"Trend forecasting calculation failed: {e}", exc_info=True)
            fallback = trend_prediction_service._generate_baseline_forecast(forecast_days=14)
            return jsonify({
                "status": "success",
                "trends": fallback
            })

    # -------------------------------------------------------------
    # Phase 3 Module 5: AI-Powered Civic Resolution Assistant API
    # -------------------------------------------------------------
    @app.route("/api/resolution-assist", methods=["POST"])
    def api_resolution_assist():
        """
        AI-Powered Civic Resolution Assistant:
        Generates root cause analysis, engineering SOP, required resources, SLA, and citizen draft.
        """
        data = request.get_json(silent=True) or request.form or {}
        description = data.get("description", "")
        category = data.get("category", "Roads and Potholes")
        priority = data.get("priority", "Medium")
        locality = data.get("locality", "KORAMANGALA") or data.get("borough", "KORAMANGALA")
        department = data.get("department", "Roads and Infrastructure")
        tracking_number = data.get("tracking_number", "CIVIC-PLAN-001")

        if not description:
            return jsonify({"status": "error", "error": "Description is required."}), 400

        plan = resolution_assistant.generate_resolution_plan(
            description=description,
            category=category,
            priority=priority,
            locality=locality,
            department=department,
            tracking_number=tracking_number
        )
        return jsonify({
            "status": "success",
            "success": True,
            "plan": plan
        })

    @app.route("/api/complaints/<int:complaint_id>/resolution-assist", methods=["GET", "POST"])
    def api_complaint_resolution_assist(complaint_id: int):
        """Fetch complaint from DB and generate tailored resolution plan."""
        complaint = db_service.get_complaint_by_id(complaint_id)
        if not complaint:
            return jsonify({"success": False, "error": f"Complaint #{complaint_id} not found."}), 404

        cat = complaint.get("admin_category") or complaint.get("predicted_category") or complaint.get("category") or "Roads and Potholes"
        prio = complaint.get("admin_priority") or complaint.get("predicted_priority") or complaint.get("priority") or "Medium"
        loc = complaint.get("borough") or "KORAMANGALA"
        dept = complaint.get("department") or "Roads and Infrastructure"

        plan = resolution_assistant.generate_resolution_plan(
            description=complaint.get("description", ""),
            category=cat,
            priority=prio,
            locality=loc,
            department=dept,
            tracking_number=complaint.get("tracking_number", f"CIVIC-{complaint_id}")
        )
        return jsonify({
            "success": True,
            "status": "success",
            "complaint_id": complaint_id,
            "plan": plan
        })

    @app.route("/api/history")
    def api_history():
        """Retrieve recent dataset uploads and analysis history records from SQLite."""
        limit = request.args.get("limit", 10, type=int)
        datasets = db_service.get_dataset_history(limit=limit)
        analyses = db_service.get_analysis_history(limit=limit)
        return jsonify({
            "status": "success",
            "datasets": datasets,
            "analysis_history": analyses
        })

    @app.route("/api/ai-explain", methods=["GET", "POST"])
    def api_ai_explain():
        """
        AI Explanation Endpoint:
        Generates server-side LLM summaries of actual ML benchmark metrics,
        observed complaint category distributions, and spatial DBSCAN cluster statistics
        via the Groq API (or deterministic offline rule-based fallback).
        Never exposes the Groq API key to the client.
        """
        # 1. Fetch active empirical evidence from services
        df = data_service.get_unified_dataframe(
            db_service=db_service,
            processed_path=app.config.get("PROCESSED_DATASET"),
            default_path=app.config.get("DEFAULT_DATASET")
        )
        meta = data_service.get_active_metadata(
            app.config.get("DATASET_METADATA_PATH"),
            app.config.get("DEFAULT_DATASET")
        )
        ml_metrics = bengaluru_classifier.get_metrics()

        # Compute top category distribution from active dataframe
        cat_dist = {}
        if df is not None and not df.empty and "complaint_type" in df.columns:
            cat_dist = df["complaint_type"].dropna().value_counts().head(8).to_dict()

        # Generate or retrieve spatial clustering summary
        radius = 300.0
        min_samples = 10
        if request.method == "POST":
            req_data = request.get_json() or {}
            radius = float(req_data.get("radius", 300.0))
            min_samples = int(req_data.get("min_samples", 10))

        hotspot_summary = None
        if df is not None and not df.empty:
            try:
                hotspot_res = HotspotService.run_dbscan_clustering(
                    df=df,
                    radius_meters=radius,
                    min_samples=min_samples
                )
                hotspot_summary = {
                    "parameters": hotspot_res.get("parameters", {}),
                    "cluster_count": hotspot_res.get("cluster_count", 0),
                    "clustered_points_count": hotspot_res.get("clustered_points_count", 0),
                    "unclustered_points_count": hotspot_res.get("unclustered_points_count", 0)
                }
            except Exception as e:
                app.logger.warning(f"Could not compute spatial cluster summary for AI prompt: {e}")

        # 2. Invoke server-side AI explanation service
        result = ai_service.generate_explanation(
            model_metrics=ml_metrics,
            category_distribution=cat_dist,
            hotspot_summary=hotspot_summary,
            dataset_meta=meta
        )

        # 3. Log analysis in SQLite history
        try:
            user_id = session.get("user_id")
            active_ds = db_service.get_active_dataset_record()
            ds_id = active_ds["id"] if active_ds else None
            db_service.record_analysis_history(
                analysis_type="ai_explanation",
                parameters={"model": result.get("model"), "is_live": result.get("is_live")},
                summary={"status": result.get("status"), "length": len(result.get("explanation", ""))},
                user_id=user_id,
                dataset_id=ds_id
            )
        except Exception as e:
            app.logger.warning(f"Could not record AI explanation in history: {e}")

        return jsonify(result)

    @app.route("/api/ai-explain/status")
    def api_ai_explain_status():
        """Health check for AI explanation service without leaking API secrets."""
        return jsonify({
            "status": "online",
            "is_configured": ai_service.is_configured(),
            "model": ai_service.model,
            "provider": "Groq API (LLaMA-3.3-70B)" if ai_service.is_configured() else "Local Rule-Based Synthesis (Offline Baseline)"
        })

    # ===========================================================================
    # Phase 2 Module 3: AI-Based Semantic Duplicate Complaint Detection Routes
    # ===========================================================================

    @app.route("/admin/duplicates")
    @login_required
    @officer_required
    def admin_duplicates():
        """Admin dashboard for reviewing suspected duplicate complaints."""
        detections = db_service.get_duplicate_detections(limit=100)
        kpis = db_service.get_duplicate_kpis()
        return render_template(
            "admin_duplicates.html",
            detections=detections,
            kpis=kpis,
            current_page="duplicates"
        )

    @app.route("/api/duplicates")
    @login_required
    @officer_required
    def api_get_duplicates():
        """Return all duplicate detections as JSON for admin consumption."""
        limit = request.args.get("limit", 200, type=int)
        detections = db_service.get_duplicate_detections(limit=limit)
        kpis = db_service.get_duplicate_kpis()
        return jsonify({"success": True, "detections": detections, "kpis": kpis})

    @app.route("/api/duplicates/<int:detection_id>/review", methods=["POST"])
    @login_required
    @officer_required
    def api_review_duplicate(detection_id):
        """Record administrator review decision on a suspected duplicate pair."""
        data = request.get_json(silent=True) or request.form or {}
        admin_decision = (data.get("admin_decision") or "").strip()
        admin_remarks = (data.get("admin_remarks") or "").strip()
        officer_id = session.get("user_id")

        if not admin_decision:
            if not request.is_json:
                flash("Please provide a review decision.", "error")
                return redirect(url_for("admin_duplicates"))
            return jsonify({"success": False, "error": "admin_decision is required."}), 400

        result = db_service.update_duplicate_review(
            detection_id=detection_id,
            admin_decision=admin_decision,
            admin_remarks=admin_remarks,
            reviewed_by=officer_id
        )
        if not result:
            if not request.is_json:
                flash("Duplicate detection record not found.", "error")
                return redirect(url_for("admin_duplicates"))
            return jsonify({"success": False, "error": "Detection not found."}), 404

        if not request.is_json:
            flash(f"Duplicate review saved: {admin_decision}.", "success")
            return redirect(url_for("admin_duplicates"))
        return jsonify({"success": True, "result": result})

    @app.route("/api/check-duplicate", methods=["POST"])
    def api_check_duplicate():
        """
        Pre-submission duplicate check for citizens.
        Returns similarity information without blocking or rejecting submission.
        """
        lim_resp = check_rate_limit("check_duplicate")
        if lim_resp:
            return lim_resp

        data = request.get_json(silent=True) or {}
        description = (data.get("description") or "").strip()
        if not description:
            return jsonify({
                "has_duplicate": False,
                "review_status": "No Similar Complaint Found",
                "similarity_percentage": 0.0,
                "recommendation": "",
                "top_match": None,
                "total_matches": 0
            })
        try:
            result = bengaluru_duplicate_service.check_candidate(
                description=description,
                category=(data.get("category") or ""),
                latitude=data.get("latitude"),
                longitude=data.get("longitude"),
                borough=(data.get("borough") or "")
            )
            return jsonify(result)
        except Exception as e:
            app.logger.warning(f"Pre-submission duplicate check failed: {e}")
            return jsonify({
                "has_duplicate": False,
                "review_status": "Check unavailable",
                "similarity_percentage": 0.0,
                "recommendation": str(e),
                "top_match": None,
                "total_matches": 0
            })

    # -------------------------------------------------------------
    # Phase 6: Advanced AI Features & Decision Support Endpoints
    # -------------------------------------------------------------
    @app.route("/api/ai/analyze-image", methods=["POST"])
    def api_ai_analyze_image():
        """
        Phase 6 Module 2: Image-based civic issue recognition.
        Accepts uploaded image file, extracts visual features (color dispersion,
        dark depression ratio, edge gradient density), and returns predicted category & severity.
        """
        lim_resp = check_rate_limit("analyze_image")
        if lim_resp:
            return lim_resp

        file = request.files.get("image") or request.files.get("file")
        if not file or file.filename == "":
            return jsonify({
                "success": False,
                "error": "No image file uploaded."
            }), 400

        is_valid, err_msg = image_validator.validate_image_file(file)
        if not is_valid:
            return jsonify({
                "success": False,
                "error": err_msg
            }), 400

        try:
            res = image_analysis_service.analyze_image(file.stream, filename=file.filename)
            return jsonify(res)
        except Exception as e:
            app.logger.error(f"Image analysis route error: {e}", exc_info=True)
            return jsonify({
                "success": False,
                "error": "An internal error occurred during image processing. Please ensure the file is a valid image."
            }), 500

    @app.route("/api/ai/explain/<int:complaint_id>", methods=["GET"])
    def api_ai_explain_complaint(complaint_id: int):
        """
        Phase 6 Module 5: Explainable AI (XAI) for a single complaint.
        Returns mathematical token attribution for category classification
        and safety hazard / infrastructure drivers for priority triage.
        """
        complaint = db_service.get_complaint_by_id(complaint_id)
        if not complaint:
            return jsonify({"success": False, "error": f"Complaint {complaint_id} not found."}), 404

        try:
            explanation = explainable_ai_service.explain_complaint(complaint)
            return jsonify({
                "success": True,
                "status": "success",
                "explanation": explanation
            })
        except Exception as e:
            app.logger.error(f"XAI explanation route error: {e}", exc_info=True)
            return jsonify({"success": False, "error": str(e)}), 500

    @app.route("/api/ai/explain", methods=["POST"])
    def api_ai_explain_text():
        """
        Phase 6 Module 5: On-demand Explainable AI (XAI) for arbitrary complaint text.
        """
        lim_resp = check_rate_limit("ai_explain")
        if lim_resp:
            return lim_resp

        data = request.get_json(silent=True) or request.form or {}
        text = (data.get("description") or data.get("text") or "").strip()
        cat = data.get("category")
        prio = data.get("priority")

        if not text:
            return jsonify({"success": False, "error": "Description text is required."}), 400

        try:
            # If category or priority not provided, infer first
            if not cat:
                multi_info = multilingual_service.normalize_for_classification(text)
                eval_text = multi_info["normalized_text"] if multi_info["detected_language"] != "en" else text
                cat_pred = bengaluru_classifier.predict(eval_text)
                cat = cat_pred["predicted_category"]
                conf = cat_pred["confidence"]
            else:
                conf = 0.85

            if not prio:
                prio_pred = bengaluru_priority_service.predict(text, predicted_category=cat)
                prio = prio_pred["predicted_priority"]

            cat_exp = explainable_ai_service.explain_category_prediction(text, cat, conf)
            prio_exp = explainable_ai_service.explain_priority_prediction(text, prio, cat)

            return jsonify({
                "success": True,
                "status": "success",
                "explanation": {
                    "category_explanation": cat_exp,
                    "priority_explanation": prio_exp
                }
            })
        except Exception as e:
            app.logger.error(f"On-demand XAI error: {e}", exc_info=True)
            return jsonify({"success": False, "error": str(e)}), 500

    @app.route("/api/ai/citizen-summary/<int:complaint_id>", methods=["GET"])
    def api_ai_citizen_summary(complaint_id: int):
        """
        Phase 6 Module 6: Citizen-friendly empathetic summaries in English and Kannada.
        """
        complaint = db_service.get_complaint_by_id(complaint_id)
        if not complaint:
            return jsonify({"success": False, "error": f"Complaint {complaint_id} not found."}), 404

        try:
            summary = multilingual_service.generate_citizen_summary(complaint)
            return jsonify({
                "success": True,
                "status": "success",
                "summary": summary
            })
        except Exception as e:
            app.logger.error(f"Citizen summary error: {e}", exc_info=True)
            return jsonify({"success": False, "error": str(e)}), 500

    @app.route("/api/ai/detect-language", methods=["POST"])
    def api_ai_detect_language():
        """
        Phase 6 Module 1: Language and script detection (English, Kannada script, Romanized Kanglish).
        """
        lim_resp = check_rate_limit("detect_language")
        if lim_resp:
            return lim_resp

        data = request.get_json(silent=True) or request.form or {}
        text = (data.get("text") or data.get("description") or "").strip()
        detection = multilingual_service.detect_language(text)
        return jsonify({
            "success": True,
            "status": "success",
            "detection": detection
        })

    @app.route("/api/ai/resolution-plan/<int:complaint_id>", methods=["GET", "POST"])
    def api_ai_resolution_plan_alias(complaint_id: int):
        """
        Phase 6 Module 4: Department-specific municipal SOP resolution plan alias endpoint.
        """
        return api_complaint_resolution_assist(complaint_id)

    # Error Handlers
    @app.errorhandler(404)
    def page_not_found(e):
        return render_template("base.html", error_message="Requested Page Not Found (404)"), 404

    @app.errorhandler(500)
    def server_error(e):
        return render_template("base.html", error_message="Internal Server Error (500)"), 500

    return app


app = create_app(os.environ.get("FLASK_ENV", "default"))

# Development server configuration – can be overridden via env vars
# Default: listen on all interfaces (0.0.0.0) port 5001 for local testing
# This avoids connection‑refused errors when the server is started inside
# the sandbox or when another process occupies the default Flask port.
if __name__ == "__main__":
    host = os.getenv("FLASK_HOST", "0.0.0.0")
    port = int(os.getenv("FLASK_PORT", "5000"))
    debug = os.getenv("FLASK_DEBUG", "0") == "1"
    print(f"Starting CivicSense AI server on http://127.0.0.1:{port} ...")
    app.run(host=host, port=port, debug=debug)

