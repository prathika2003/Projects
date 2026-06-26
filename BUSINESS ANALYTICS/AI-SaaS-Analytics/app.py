import os
import json
from flask import Flask, render_template, request, redirect, url_for, flash, send_from_directory, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
from dotenv import load_dotenv

from models import db, User, Dataset, AIReport
from utils.data_processor import process_csv
from utils.groq_client import get_ai_insights, ai_chat_response
from utils.pdf_generator import generate_pdf_report

# Load environment variables
from pathlib import Path
env_path = Path(__file__).parent / '.env'
load_dotenv(dotenv_path=env_path, override=True)
print(f"DEBUG: .env loaded from {env_path}")

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'saas-analytics-secret-42')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///saas_analytics.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['UPLOAD_FOLDER'] = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'uploads')
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024 # 16MB limit

# Initialize DB
db.init_app(app)

# Initialize Login Manager
login_manager = LoginManager()
login_manager.login_view = 'login'
login_manager.init_app(app)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Ensure upload folder exists
if not os.path.exists(app.config['UPLOAD_FOLDER']):
    os.makedirs(app.config['UPLOAD_FOLDER'])

# --- Routes ---

@app.route('/')
def index():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        password = request.form.get('password')
        
        user_exists = User.query.filter_by(email=email).first()
        if user_exists:
            flash('Email already registered.', 'danger')
            return redirect(url_for('register'))
            
        new_user = User(
            name=name, 
            email=email, 
            password_hash=generate_password_hash(password, method='scrypt')
        )
        db.session.add(new_user)
        db.session.commit()
        login_user(new_user)
        flash('Registration successful!', 'success')
        return redirect(url_for('dashboard'))
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        user = User.query.filter_by(email=email).first()
        
        if user and check_password_hash(user.password_hash, password):
            login_user(user)
            return redirect(url_for('dashboard'))
        flash('Invalid email or password.', 'danger')
    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Logged out successfully.', 'info')
    return redirect(url_for('index'))

@app.route('/dashboard')
@login_required
def dashboard():
    datasets = Dataset.query.filter_by(user_id=current_user.id).order_by(Dataset.upload_date.desc()).all()
    
    total_rev = sum(d.total_revenue for d in datasets)
    total_orders = sum(d.total_orders for d in datasets)
    avg_growth = sum(d.growth_rate for d in datasets) / len(datasets) if datasets else 0
    
    return render_template('dashboard.html', datasets=datasets, total_rev=total_rev, total_orders=total_orders, avg_growth=avg_growth)

@app.route('/upload', methods=['POST'])
@login_required
def upload_file():
    if 'file' not in request.files:
        flash('No file part', 'warning')
        return redirect(url_for('dashboard'))
    
    file = request.files['file']
    industry = request.form.get('industry', 'General')
    
    if file.filename == '':
        flash('No selected file', 'warning')
        return redirect(url_for('dashboard'))
        
    if file and file.filename.lower().endswith('.csv'):
        filename = secure_filename(file.filename)
        # Add timestamp to filename to avoid collisions
        from datetime import datetime
        filename = f"{datetime.now().strftime('%Y%m%d_%H%M%S')}_{filename}"
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(file_path)
        
        # Process CSV using Pandas
        summary, error = process_csv(file_path)
        if error:
            flash(f"Error processing CSV: {error}", 'danger')
            return redirect(url_for('dashboard'))
            
        # Save Dataset record to SQLite
        new_dataset = Dataset(
            user_id=current_user.id,
            file_name=file.filename,
            industry=industry,
            total_revenue=summary['total_revenue'],
            growth_rate=summary['growth_rate'],
            avg_order_value=summary['avg_order_value'],
            total_orders=summary['total_orders'],
            top_product=summary['top_product'],
            processed_data_json=json.dumps(summary)
        )
        db.session.add(new_dataset)
        db.session.commit()
        
        # Generate AI Insights via Groq
        insights = get_ai_insights(summary, industry)
        new_report = AIReport(
            dataset_id=new_dataset.id,
            generated_insights=insights
        )
        db.session.add(new_report)
        db.session.commit()
        
        flash('Analysis complete!', 'success')
        return redirect(url_for('view_report', dataset_id=new_dataset.id))
    
    flash('Invalid file type. Please upload a CSV.', 'danger')
    return redirect(url_for('dashboard'))

@app.route('/report/<int:dataset_id>')
@login_required
def view_report(dataset_id):
    dataset = Dataset.query.get_or_404(dataset_id)
    if dataset.user_id != current_user.id:
        flash('Access denied.', 'danger')
        return redirect(url_for('dashboard'))
        
    report = AIReport.query.filter_by(dataset_id=dataset_id).first()
    summary = json.loads(dataset.processed_data_json)
    
    return render_template('report.html', dataset=dataset, report=report, summary=summary)

@app.route('/chat/<int:dataset_id>', methods=['POST'])
@login_required
def chat(dataset_id):
    dataset = Dataset.query.get_or_404(dataset_id)
    if dataset.user_id != current_user.id:
        return jsonify({"error": "Unauthorized"}), 403
        
    summary = dataset.processed_data_json
    data = request.get_json()
    question = data.get('question')
    
    if not question:
        return jsonify({"error": "No question provided"}), 400
        
    response = ai_chat_response(question, summary)
    return jsonify({"response": response})

@app.route('/download_pdf/<int:dataset_id>')
@login_required
def download_pdf(dataset_id):
    dataset = Dataset.query.get_or_404(dataset_id)
    if dataset.user_id != current_user.id:
        return "Unauthorized", 403
        
    report = AIReport.query.filter_by(dataset_id=dataset_id).first()
    summary = json.loads(dataset.processed_data_json)
    
    pdf_filename = f"Business_Report_{dataset_id}.pdf"
    pdf_path = generate_pdf_report(report.generated_insights, summary, pdf_filename)
    
    return send_from_directory(app.config['UPLOAD_FOLDER'], pdf_filename, as_attachment=True)

@app.route('/delete/<int:dataset_id>', methods=['POST'])
@login_required
def delete_dataset(dataset_id):
    dataset = Dataset.query.get_or_404(dataset_id)
    if dataset.user_id != current_user.id:
        return "Unauthorized", 403
    
    # Delete related reports first
    AIReport.query.filter_by(dataset_id=dataset_id).delete()
    db.session.delete(dataset)
    db.session.commit()
    flash('Analysis deleted.', 'info')
    return redirect(url_for('dashboard'))

@app.route('/datasets')
@login_required
def datasets():
    user_datasets = Dataset.query.filter_by(user_id=current_user.id).order_by(Dataset.upload_date.desc()).all()
    return render_template('datasets.html', datasets=user_datasets)

@app.route('/insights')
@login_required
def insights():
    user_datasets = Dataset.query.filter_by(user_id=current_user.id).order_by(Dataset.upload_date.desc()).all()
    return render_template('insights.html', datasets=user_datasets)

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, port=5000)
