# -*- coding: utf-8 -*-
"""
CivicSense AI - Full Report Structure and Data
Contains structured text, tables, pseudocode, and references for all 9 chapters.
"""

CHAPTERS = [
    {
        "id": "1",
        "title": "CHAPTER 1 – INTRODUCTION",
        "sections": [
            {
                "num": "1.1",
                "title": "Aim of the Project",
                "content": [
                    "The primary aim of CivicSense AI is to design, develop, and evaluate an intelligent, data-driven public complaint analysis and civic issue decision-support platform tailored for metropolitan urban governance in Bengaluru, Karnataka.",
                    "Rapid urbanization across Bengaluru has led to exponential growth in civic grievances (BBMP Annual Report [1]) regarding road conditions, municipal solid waste management, drinking water supply disruptions, sewage overflows, and electrical infrastructure failures. Conventional civic portals function merely as passive electronic postboxes: citizen submissions arrive as unstructured, free-form text, requiring exhaustive manual triage by human municipal operators. This workflow results in severe departmental misrouting, extended resolution delays, delayed response to life-threatening hazards, redundant processing of duplicate complaints, and minimal feedback to affected residents.",
                    "CivicSense AI addresses these systemic challenges by embedding computational intelligence directly into the civic intake and administrative triage pipelines. By integrating Natural Language Processing (NLP), machine learning priority classification, geospatial clustering, semantic duplicate detection, heuristic image analysis, and explainable artificial intelligence (XAI), the system automates complaint understanding, streamlines departmental assignment, detects municipal distress hotspots, and empowers civic officers with actionable Standard Operating Procedures (SOPs)."
                ]
            },
            {
                "num": "1.2",
                "title": "Objectives of the Project",
                "content": [
                    "The specific academic and engineering objectives of the CivicSense AI project include:",
                    "1. Automated Multilingual Complaint Understanding: To implement an NLP classification pipeline using TF-IDF n-gram vectorization and calibrated multinomial Logistic Regression that classifies unstructured complaints into 6 municipal categories (Roads and Potholes, Garbage and Waste, Water Supply, Drainage and Sewage, Streetlights, and Traffic Infrastructure), supporting English, native Kannada script, and Romanized Kanglish.",
                    "2. Context-Aware Priority Triage: To construct a risk-aware urgency triage engine that evaluates textual severity, spatial hazard markers, and institutional proximity indicators to classify grievances into Low, Medium, High, and Critical tiers, providing transparent reasoning for municipal officers.",
                    "3. Geospatial Semantic Duplicate Complaint Detection: To formulate and implement a multi-condition deduplication algorithm combining dense text embeddings (Sentence-BERT architecture) [14], municipal category compatibility checks, and spherical Haversine distance (Sinnott [5]) calculations to prevent duplicate complaint inflation while maintaining distinct geographic incidents.",
                    "4. Heuristic Computer Vision Image Recognition: To develop a lightweight, deterministic image analysis engine using PIL (Pillow) and NumPy that extracts visual features (dark asphalt cavity depressions, multi-spectral color dispersion, and edge gradient densities) to detect road craters, illegal garbage dumps, road fractures, and night-time lighting outages without heavy GPU dependencies.",
                    "5. Automated Departmental Routing & SLA Assignment: To establish an algorithmic routing matrix mapping civic categories and urgency levels to configured Bengaluru municipal agencies (BBMP Road Infrastructure, BBMP Solid Waste Management, BWSSB [15], BESCOM, and BTP) along with time-bound Service Level Agreements (SLAs).",
                    "6. Explainable AI (XAI) [6] & Citizen Transparency: To construct transparent feature-attribution mechanisms providing municipal engineers with token-level classification rationales and generating plain-language, bilingual (English and Kannada) status summaries for citizens.",
                    "7. Geospatial Density Clustering & Predictive Forecasting: To execute DBSCAN density clustering with Haversine metrics to uncover civic complaint hotspots across Bengaluru's 8 municipal zones and forecast weekly complaint trajectories using velocity models.",
                    "8. Production Hardening & Security Assurance: To enforce defensive web application controls including role-based access control (RBAC), sliding-window rate limiting, cryptographic CSRF validation conforming to OWASP guidelines [13], strict file upload MIME verification, and SQL covering indexes, verified through comprehensive automated testing."
                ]
            }
        ]
    },
    {
        "id": "2",
        "title": "CHAPTER 2 – LITERATURE SURVEY",
        "sections": [
            {
                "num": "2.1",
                "title": "Existing System and Proposed System",
                "content": [
                    "Public grievance redressal mechanisms are essential components of responsive municipal governance. However, existing municipal portals exhibit critical operational limitations that undermine operational efficacy.",
                    "Existing Systems Overview:",
                    "Traditional civic complaint systems—such as municipal call centers, centralized web forms, and standard grievance portals—suffer from several structural drawbacks:",
                    "- Unstructured Textual Intake: Citizens describe grievances in disparate styles, often mixing English with regional terminology (e.g., 'dodda gundi', 'kachada', 'charandi'). Existing systems rely entirely on human clerical workers to read, interpret, and manually tag categories.",
                    "- Manual Triage & Misrouting: Grievances are frequently dispatched to incorrect municipal departments. For instance, stormwater drainage overflowing onto a major road is often routed to BBMP Roads rather than BWSSB or BBMP Stormwater Drainage, resulting in bureaucratic passing of responsibility and weeks of resolution delay.",
                    "- Inability to Detect Duplicates: When a major water pipe bursts or a deep crater forms on an arterial road, dozens of citizens submit independent complaints. Existing systems treat each submission as an isolated event, creating artificial backlogs and diluting administrative focus.",
                    "- Subjective Priority Assessment: Urgency is either self-assigned by citizens (leading to priority inflation) or uniformly categorized as 'Normal', causing hazardous emergencies (e.g., open high-voltage cables or deep road craters near schools) to wait in standard queues.",
                    "- Lack of Explainability and Transparency: Citizens receive automated numeric tracking IDs with zero visibility into triage decisions, leading to public frustration and repetitive follow-up submissions.",
                    "Proposed System – CivicSense AI:",
                    "CivicSense AI introduces a unified, multi-tier computational framework that transforms raw civic complaints into actionable, auditable municipal workflows. Key differentiators include:",
                    "- Multilingual and Multimodal Ingestion: Accepts textual reports in English, Kannada script, and Kanglish, complemented by photographic evidence analyzed through deterministic feature extraction.",
                    "- Intelligent Machine Learning Triage: Employs TF-IDF and calibrated Logistic Regression to achieve automated categorization and priority triage with confidence scores and uncertainty thresholds.",
                    "- Multi-Criteria Deduplication: Evaluates semantic similarity alongside geographic proximity (Haversine formula within an 800m urban block threshold), preventing false positive merges while grouping proximate incidents.",
                    "- Automated Agency Routing: Directly maps complaints to configured municipal bodies with standard operating procedures and SLA timelines.",
                    "- Explainable AI: Provides token attribution and hazard indicators for administrative scrutiny, while delivering bilingual plain-language updates to citizens."
                ],
                "table": {
                    "caption": "Table 2.1: Comparative Analysis between Existing Systems and CivicSense AI",
                    "headers": ["Feature / Dimension", "Traditional Civic Portals", "Commercial Helpdesk Tools", "CivicSense AI (Proposed)"],
                    "rows": [
                        ["Intake Modality", "Manual web form text only", "Text and email tickets", "Multilingual text (EN/KN) & photo analysis"],
                        ["Category Assignment", "Manual human clerical triage", "Keyword rule matching", "TF-IDF + Calibrated Logistic Regression"],
                        ["Urgency / Priority", "Self-selected or default static", "Static priority rules", "Context-aware ML + safety hazard analysis"],
                        ["Duplicate Handling", "None (all tickets treated as new)", "Exact string matching", "Semantic embeddings + Haversine distance"],
                        ["Visual Evidence", "Static attachment without analysis", "File attachment storage only", "PIL/NumPy heuristic feature extraction"],
                        ["Geospatial Clustering", "Tabular address listing", "Basic map pin plotting", "DBSCAN density clustering with Haversine"],
                        ["Explainability (XAI)", "Black-box clerical queue", "No algorithmic explanation", "Token feature attribution & hazard rationale"],
                        ["Officer Decision Support", "Manual status updating", "Generic canned replies", "Groq LLaMA-3.3-70B AI assistant + SOPs"],
                        ["Security & Hardening", "Basic session cookies", "Commercial IAM", "RBAC, CSRF, sliding rate limiter, MIME audit"]
                    ]
                }
            },
            {
                "num": "2.2",
                "title": "Tools and Technology Used",
                "content": [
                    "CivicSense AI is constructed using an open-source, highly reliable technology stack selected for computational efficiency, deterministic reproducibility, and platform portability.",
                    "1. Programming Language: Python 3.12 (64-bit) serves as the primary programming language for both application logic and analytical pipelines, leveraging its robust ecosystem for scientific computing and web development.",
                    "2. Web Application Framework: Flask 3.0.3 and Werkzeug 3.0.3 [8] provide the lightweight, WSGI-compliant microframework foundation, utilizing an Application Factory pattern (`create_app()`) to ensure modular blueprint registration, testability, and isolated database contexts.",
                    "3. Relational Database Engine: SQLite 3 is utilized as the embedded relational data store [9]. It provides full ACID compliance, zero-configuration operational overhead, foreign-key relational integrity, and optimized multi-column covering indexes for fast analytical query execution.",
                    "4. Numerical Computing & Data Processing: NumPy 1.26.4 [11] and Pandas 2.2.2 [10] handle matrix computations, vector normalization, temporal rolling-window aggregations, and tabular complaint filtering.",
                    "5. Machine Learning & Natural Language Processing: Scikit-learn 1.5.0 [2] provides TF-IDF vectorizers [3], Logistic Regression, Random Forest classifiers, train/test stratified splitting, evaluation metrics (accuracy, precision, recall, macro-F1), and DBSCAN density clustering.",
                    "6. Image Processing: Pillow (PIL) 13.0.0 [12] and NumPy [11] are leveraged for heuristic computer vision feature extraction, computing asphalt cavity depression ratios, inter-channel RGB color dispersion, and Sobel-like edge gradient magnitudes.",
                    "7. Artificial Intelligence Inference: Groq API client with LLaMA-3.3-70B-Versatile [7] provides generative root-cause analysis and SOP drafting, backed by fully deterministic offline rule-based fallbacks for air-gapped environments.",
                    "8. Frontend & Visualization: HTML5, CSS3, JavaScript (ES6+), Bootstrap styling, Chart.js for analytical trend visualizations, and Leaflet.js / OpenStreetMap for interactive geospatial hotspot rendering.",
                    "9. Automated Testing Framework: Python's standard `unittest` and `pytest 8.2.2` power the 176-test automated verification suite, covering unit tests, integration journeys, security protections, and regression invariants."
                ]
            },
            {
                "num": "2.3",
                "title": "Hardware and Software Requirements",
                "content": [
                    "The operational requirements for hosting, developing, and executing CivicSense AI are detailed below:",
                    "Hardware Requirements (Development & Server Hosting):",
                    "- Processor: Multi-core x86-64 CPU (Intel Core i5/i7/i9 or AMD Ryzen 5/7/9, 2.0 GHz or higher).",
                    "- RAM: Minimum 8 GB (16 GB recommended for concurrent NLP model caching and vector embedding generation).",
                    "- Disk Storage: Minimum 5 GB of free solid-state storage (SSD) for operating system, virtual environment, models, and SQLite database storage.",
                    "- Network: Standard TCP/IP network interface (HTTP/HTTPS) for local or cloud client access and optional Groq API external communication.",
                    "Software Requirements:",
                    "- Operating System: Microsoft Windows 10/11 (64-bit), Ubuntu Linux 20.04/22.04 LTS, or macOS 12+.",
                    "- Runtime Environment: Python 3.10 to Python 3.12 (64-bit).",
                    "- Web Browser: Google Chrome 110+, Mozilla Firefox 110+, or Microsoft Edge 110+ with JavaScript enabled.",
                    "- Core Python Libraries: Flask 3.0.3, scikit-learn 1.5.0, pandas 2.2.2, numpy 1.26.4, pillow 13.0.0, joblib 1.4.2."
                ]
            }
        ]
    },
    {
        "id": "3",
        "title": "CHAPTER 3 – SOFTWARE REQUIREMENTS SPECIFICATION",
        "sections": [
            {
                "num": "3.1",
                "title": "Users",
                "content": [
                    "CivicSense AI supports four clearly distinguished user categories, governed by role-based access control (RBAC):",
                    "1. Citizen User: Registered residents who submit civic complaints, upload photographic evidence, receive AI-generated category/priority predictions, review duplicate warnings, track complaint lifecycle stages in real-time, and view bilingual plain-language resolution summaries.",
                    "2. Municipal Officer / Reviewer: Authorized departmental engineers and complaint triage officers who review assigned grievances, inspect Explainable AI (XAI) [6] feature attributions, invoke AI-assisted Standard Operating Procedures (SOPs), update complaint statuses, and record official resolution notes.",
                    "3. Municipal Administrator: Senior urban governance directors with full administrative visibility across all 8 Bengaluru municipal zones, managing citizen accounts, auditing duplicate detection logs, monitoring departmental SLA compliance, and inspecting DBSCAN hotspot clusters.",
                    "4. Public Visitor: Unauthenticated residents who access public tracking portals by entering unique tracking identifiers and inspect public civic issue trend forecasts."
                ]
            },
            {
                "num": "3.2",
                "title": "Functional Requirements",
                "content": [
                    "The functional capabilities implemented in CivicSense AI are formally categorized as follows:",
                    "- FR1: User Authentication & Role-Based Access: Secure user registration and login supporting Citizen, Officer, and Administrator roles with bcrypt/scrypt password hashing and session tokens.",
                    "- FR2: Complaint Intake & Evidence Ingestion: Submission of grievances with title, description, Bengaluru locality selection, optional GPS coordinates, and photographic image uploads with size and MIME validation.",
                    "- FR3: Automated Category Classification: Ingestion of complaint text, language normalization, TF-IDF n-gram transformation, and category prediction across 6 municipal domains with uncertainty thresholding.",
                    "- FR4: Context-Aware Priority Prediction: Multi-feature triage assigning Low, Medium, High, or Critical urgency based on textual urgency keywords, hazard density, and public infrastructure proximity.",
                    "- FR5: Geospatial Semantic Duplicate Detection: Automated pre-submission and post-submission similarity checking comparing text embeddings, category compatibility, and Haversine geographic distance [5] within 800m.",
                    "- FR6: Automated Departmental Routing & SLA Allocation: Deterministic dispatching of complaints to configured municipal agencies (BBMP Roads, BBMP SWM, BWSSB [15], BESCOM, BTP) with assigned resolution timelines.",
                    "- FR7: Heuristic Computer Vision Photo Analysis: Algorithmic feature extraction on uploaded images detecting road craters, illegal garbage dumps, surface cracking, and streetlight outages.",
                    "- FR8: Explainable AI & Decision Transparency: Token-level TF-IDF feature attribution explaining category predictions and plain-language bilingual (English/Kannada) summary generation.",
                    "- FR9: Lifecycle Tracking & Status Management: End-to-end complaint lifecycle transitions (Submitted -> In Review -> Assigned -> Work in Progress -> Resolved -> Closed) with audit trails.",
                    "- FR10: Administrative Analytics & Hotspot Discovery: Interactive dashboards, temporal trend velocity forecasts, and DBSCAN geospatial density clustering mapping civic distress concentrations."
                ]
            },
            {
                "num": "3.3",
                "title": "Non-Functional Requirements",
                "content": [
                    "CivicSense AI enforces stringent non-functional engineering standards:",
                    "1. Security: CSRF token verification on all POST/PUT/DELETE web form requests; in-memory sliding-window rate limiting (60 requests/minute per client IP) on API endpoints; strict image upload validation (magic-byte header inspection, PIL image integrity verification, 5MB ceiling); defensive HTTP headers (`X-Content-Type-Options: nosniff`, `X-Frame-Options: SAMEORIGIN`, `X-XSS-Protection: 1; mode=block`, `Referrer-Policy: strict-origin-when-cross-origin`); sanitized error responses preventing internal stack-trace disclosure.",
                    "2. Usability: Intuitive web interfaces with responsive layouts across desktop and mobile devices; pre-submission AI insight previews warning citizens of potential duplicates and auto-suggesting categories; bilingual English and Kannada text summaries.",
                    "3. Reliability & Fault Tolerance: 100% deterministic offline fallback architectures across all AI services (NLP fallback pipelines, heuristic computer vision, and rule-based resolution drafting) guaranteeing uninterrupted operation during external network or API outages.",
                    "4. Maintainability: Modular service-oriented architecture isolating database access, NLP classification, image analysis, and security controls into distinct, testable service classes with comprehensive logging.",
                    "5. Performance & Responsiveness: Sub-50ms query execution across administrative dashboards powered by 5 multi-column SQLite covering indexes; sub-100ms inference time for category and priority classification.",
                    "6. Scalability: Clean separation between live transactional SQLite data and historical benchmark datasets, supporting seamless migration to client-server RDBMS (PostgreSQL) as complaint volumes scale.",
                    "7. Portability: Pure Python application stack operating consistently across Microsoft Windows, Linux, and macOS without requiring proprietary external binaries or GPU hardware."
                ]
            }
        ]
    },
    {
        "id": "4",
        "title": "CHAPTER 4 – SYSTEM DESIGN AND ANALYSIS",
        "sections": [
            {
                "num": "4.1",
                "title": "System Architecture",
                "content": [
                    "CivicSense AI employs a robust 4-tier architectural design adhering to modern software engineering principles [17], [18] ensuring high cohesion, loose coupling, and defensive security isolation [17], [18]:",
                    "1. Presentation Layer (Client Interface): Delivered via standards-compliant HTML5, CSS3, JavaScript (ES6+), Bootstrap, Chart.js, and Leaflet.js. Provides citizen complaint submission forms, real-time AI insight cards, tracking consoles, officer triage dashboards, and interactive hotspot maps.",
                    "2. Application & Controller Layer (Flask WSGI): Built on Flask 3.0.3, this layer orchestrates HTTP routing, session authentication, CSRF validation, rate limiting, and input sanitization. Implements the Application Factory pattern (`create_app()`) to register web views and JSON REST API endpoints.",
                    "3. Intelligent Services Layer (AI/ML & Business Logic): Houses decoupled domain engines including BengaluruNLPClassifier, BengaluruPriorityService, BengaluruDuplicateService, ImageAnalysisService, DepartmentRoutingService, ExplainableAIService, MultilingualService, CivicResolutionAssistant, HotspotService, and SecurityService.",
                    "4. Data Persistence Layer (SQLite Database): Manages transactional persistence via SQLite 3, utilizing optimized relational schemas (`users`, `complaints`, `complaint_history`, `duplicate_detections`, `complaint_embeddings`, `datasets`, `analysis_history`) with ACID compliance and covering indexes."
                ],
                "diagram": (
                    "+-----------------------------------------------------------------------------------+\n"
                    "|                           1. PRESENTATION LAYER (CLIENT UI)                       |\n"
                    "|  +--------------------+  +----------------------+  +---------------------------+  |\n"
                    "|  | Citizen Portal     |  | Officer Resolution   |  | Admin Analytics Dashboard |  |\n"
                    "|  | - Submit Complaint |  | - Complaint Review   |  | - Hotspot Map (Leaflet)   |  |\n"
                    "|  | - AI Insight Card  |  | - XAI Explanations   |  | - Temporal Trend Charts   |  |\n"
                    "|  | - Live Tracking    |  | - SOP Generator (AI) |  | - Duplicate Audit Console |  |\n"
                    "|  +--------------------+  +----------------------+  +---------------------------+  |\n"
                    "+-----------------------------------------+-----------------------------------------+\n"
                    "                                          | HTTPS / REST JSON / Forms\n"
                    "                                          v\n"
                    "+-----------------------------------------------------------------------------------+\n"
                    "|                        2. APPLICATION & CONTROLLER LAYER (FLASK)                  |\n"
                    "|  +---------------------+  +----------------------+  +--------------------------+  |\n"
                    "|  | Session Auth & RBAC |  | CSRF Token Validator |  | Sliding Rate Limiter     |\n"
                    "|  +---------------------+  +----------------------+  +--------------------------+  |\n"
                    "|  | Web Route Handlers  |  | REST API Endpoints   |  | MIME / Payload Validator |\n"
                    "|  +---------------------+  +----------------------+  +--------------------------+  |\n"
                    "+-----------------------------------------+-----------------------------------------+\n"
                    "                                          | Direct Service Invocations\n"
                    "                                          v\n"
                    "+-----------------------------------------------------------------------------------+\n"
                    "|                       3. INTELLIGENT AI / ML SERVICES LAYER                       |\n"
                    "|  +-----------------------------+  +-----------------------------+                 |\n"
                    "|  | BengaluruNLPClassifier      |  | BengaluruPriorityService    |                 |\n"
                    "|  | (TF-IDF + Logistic Reg / RF)|  | (Text + Hazard Context ML)  |                 |\n"
                    "|  +-----------------------------+  +-----------------------------+                 |\n"
                    "|  | BengaluruDuplicateService   |  | ImageAnalysisService        |                 |\n"
                    "|  | (Embeddings + Haversine)    |  | (PIL + NumPy Heuristics)    |                 |\n"
                    "|  +-----------------------------+  +-----------------------------+                 |\n"
                    "|  | DepartmentRoutingService    |  | ExplainableAIService (XAI)  |                 |\n"
                    "|  | (Agency Matrix & SLAs)      |  | (Feature Weights Attribution|                 |\n"
                    "|  +-----------------------------+  +-----------------------------+                 |\n"
                    "|  | MultilingualService         |  | CivicResolutionAssistant    |                 |\n"
                    "|  | (English, Kannada, Kanglish)|  | (Groq LLaMA-3.3-70B / Fall) |                 |\n"
                    "|  +-----------------------------+  +-----------------------------+                 |\n"
                    "|  | HotspotService              |  | TrendPredictionService      |                 |\n"
                    "|  | (Haversine DBSCAN Spatial [4])  |  | (Velocity Trend Forecasting)|                 |\n"
                    "|  +-----------------------------+  +-----------------------------+                 |\n"
                    "+-----------------------------------------+-----------------------------------------+\n"
                    "                                          | Parameterized SQL Queries\n"
                    "                                          v\n"
                    "+-----------------------------------------------------------------------------------+\n"
                    "|                     4. DATA PERSISTENCE LAYER (SQLITE 3 RDBMS)                    |\n"
                    "|  +-------------------+  +---------------------+  +-----------------------------+  |\n"
                    "|  | users (RBAC)      |  | complaints (Master) |  | complaint_history (Audits)  |  |\n"
                    "|  +-------------------+  +---------------------+  +-----------------------------+  |\n"
                    "|  | duplicate_detects |  | complaint_embeddings|  | 5 Multi-Column Covering Idx |  |\n"
                    "|  +-------------------+  +---------------------+  +-----------------------------+  |\n"
                    "+-----------------------------------------------------------------------------------+"
                )
            },
            {
                "num": "4.2",
                "title": "Flow Diagram",
                "content": [
                    "The operational lifecycle of a citizen grievance within CivicSense AI spans eight integrated sequential phases, illustrated below:",
                    "1. Citizen Authentication / Onboarding: Citizen logs in or registers via the citizen portal.",
                    "2. Complaint Composition: Citizen provides description, selects Bengaluru locality, inputs GPS coordinates, and attaches photo evidence.",
                    "3. Pre-Submission AI Analysis: Real-time API triggers language detection, TF-IDF category prediction, priority classification, and duplicate detection.",
                    "4. Pre-Submission Advisory: If a duplicate within 800m is detected, an informative warning card appears offering to link to the existing issue; citizen retains the option to proceed.",
                    "5. Transactional Ingestion & Routing: Complaint is saved to SQLite, assigned a unique tracking number (`BLR-YYYYMMDD-XXXX`), and routed to the configured department.",
                    "6. Administrative & Officer Review: Officer accesses complaint review console, inspects XAI token weights, and generates AI SOP resolution steps.",
                    "7. Execution & Status Transitions: Field crew performs repairs; officer updates status with resolution remarks and timestamped audit logs.",
                    "8. Citizen Closure & Bilingual Summary: Citizen tracks progress, reviews bilingual English/Kannada summary, and verifies issue resolution."
                ],
                "diagram": (
                    "[Citizen Login / Register]\n"
                    "          |\n"
                    "          v\n"
                    "[Compose Grievance & Attach Photo]\n"
                    "          |\n"
                    "          v\n"
                    "[Real-Time AI Pre-Submission Analysis]\n"
                    "  +-- NLP Category Prediction (TF-IDF + Logistic Regression)\n"
                    "  +-- Priority Urgency Triage (Low / Medium / High / Critical)\n"
                    "  +-- Heuristic Photo Feature Extraction (PIL / NumPy)\n"
                    "  +-- Semantic & Haversine Proximity Duplicate Check (800m threshold)\n"
                    "          |\n"
                    "          v\n"
                    "{Duplicate Incident Found Nearby?}\n"
                    "  |                           |\n"
                    "  | Yes                       | No\n"
                    "  v                           v\n"
                    "[Display Warning & Link]      [Direct Submission]\n"
                    "  | (Citizen confirms)\n"
                    "  +---------------------------+\n"
                    "          |\n"
                    "          v\n"
                    "[Save to SQLite DB & Generate Tracking No: BLR-YYYYMMDD-XXXX]\n"
                    "          |\n"
                    "          v\n"
                    "[Automated Department Routing & SLA Assignment (BBMP/BWSSB/BESCOM)]\n"
                    "          |\n"
                    "          v\n"
                    "[Officer Review Console: Inspect XAI Token Weights & Generate AI SOP]\n"
                    "          |\n"
                    "          v\n"
                    "[Field Resolution & Status Update (In Review -> In Progress -> Resolved)]\n"
                    "          |\n"
                    "          v\n"
                    "[Audit History Logged & Plain-Language Bilingual Summary Delivered to Citizen]"
                )
            }
        ]
    },
    {
        "id": "5",
        "title": "CHAPTER 5 – DETAILED DESIGN",
        "sections": [
            {
                "num": "5.1",
                "title": "Use Case Diagram",
                "content": [
                    "The system encapsulates interactions across four primary actors: Citizen, Municipal Officer, Municipal Administrator, and Public Visitor.",
                    "Detailed Use Case Descriptions:",
                    "- UC1 (Register / Login): All actors authenticate using role-verified credentials.",
                    "- UC2 (Submit Complaint): Citizen uploads grievance, location, and photos with real-time AI insight.",
                    "- UC3 (Track Complaint): Citizen or Public Visitor enters tracking number to view real-time lifecycle status.",
                    "- UC4 (Review & Triage Complaints): Municipal Officer inspects incoming department complaints and XAI feature attributions.",
                    "- UC5 (Generate AI Resolution Plan): Officer triggers Groq LLaMA-3.3-70B SOP generation with deterministic fallback.",
                    "- UC6 (Update Complaint Status): Officer updates status with official notes and updates resolution timestamp.",
                    "- UC7 (Audit Duplicate Complaints): Administrator inspects duplicate detection logs and merges or separates records.",
                    "- UC8 (Analyze Hotspot Map): Administrator inspects DBSCAN spatial clusters across Bengaluru wards.",
                    "- UC9 (Monitor Temporal Trends): Administrator examines 7-day and 14-day predictive complaint forecasts."
                ],
                "diagram": (
                    "+------------------------------------------------------------------------------------+\n"
                    "|                               USE CASE MODEL - CIVICSENSE AI                       |\n"
                    "|                                                                                    |\n"
                    "|   ACTORS                             SYSTEM BOUNDARY (CIVICSENSE AI)               |\n"
                    "|                                                                                    |\n"
                    "|  [CITIZEN] ---------> (UC1: Register & Authenticate)                               |\n"
                    "|      | -------------> (UC2: Submit Complaint with Photo Evidence)                 |\n"
                    "|      | -------------> (UC3: Review Pre-Submission AI Duplicate Warning)            |\n"
                    "|      +--------------> (UC4: Track Complaint Status & View Bilingual Summary)       |\n"
                    "|                                                                                    |\n"
                    "|  [OFFICER] ---------> (UC1: Register & Authenticate)                               |\n"
                    "|      | -------------> (UC5: Filter Complaints by Department & Ward)                |\n"
                    "|      | -------------> (UC6: Inspect XAI Feature Attribution Weights)               |\n"
                    "|      | -------------> (UC7: Generate AI Resolution SOP via Groq / Fallback)        |\n"
                    "|      +--------------> (UC8: Update Complaint Lifecycle Status & Notes)             |\n"
                    "|                                                                                    |\n"
                    "|  [ADMIN] -----------> (UC1: Register & Authenticate)                               |\n"
                    "|      | -------------> (UC9: Audit Semantic Duplicate Logs & Consolidation)         |\n"
                    "|      | -------------> (UC10: Explore Geospatial DBSCAN Hotspot Clusters)          |\n"
                    "|      +--------------> (UC11: Inspect Predictive Velocity Trend Forecasts)          |\n"
                    "|                                                                                    |\n"
                    "|  [PUBLIC VISITOR] --> (UC12: Query Public Tracking Portal via Tracking ID)         |\n"
                    "+------------------------------------------------------------------------------------+"
                )
            },
            {
                "num": "5.2",
                "title": "Class Diagram",
                "content": [
                    "The object-oriented design of CivicSense AI enforces strict separation between HTTP controller routing, domain business logic, and relational data access.",
                    "Key Class Responsibilities:",
                    "- DatabaseService (`db_service.py`): Encapsulates all parameterized SQLite database operations, connection lifecycle management, transaction commits, and analytical aggregation queries.",
                    "- BengaluruNLPClassifier (`bengaluru_nlp_classifier.py`): Manages TF-IDF n-gram vectorization, Logistic Regression pipeline inference, uncertainty thresholding, and probability calibration.",
                    "- BengaluruPriorityService (`bengaluru_priority_service.py`): Performs context-aware multi-feature priority scoring, extracting hazard and infrastructure risk markers.",
                    "- BengaluruDuplicateService (`bengaluru_duplicate_service.py`): Computes vector cosine similarity and Haversine geographic distance [5]s between complaints.",
                    "- ImageAnalysisService (`image_analysis_service.py`): Performs PIL/NumPy heuristic feature extraction (asphalt cavity depression, color dispersion, edge gradients).",
                    "- DepartmentRoutingService (`department_service.py`): Implements the Bengaluru civic routing matrix and SLA assignment logic.",
                    "- ExplainableAIService (`explainable_ai_service.py`): Generates token attribution rationales and hazard drivers.",
                    "- MultilingualService (`multilingual_service.py`): Detects script (English/Kannada/Kanglish) and generates bilingual summaries.",
                    "- CivicResolutionAssistant (`civic_resolution_assistant.py`): Orchestrates Groq LLaMA-3.3-70B API inference and deterministic offline SOP fallbacks."
                ],
                "diagram": (
                    "+------------------------------------+         +-------------------------------------+\n"
                    "|          DatabaseService           |         |       BengaluruNLPClassifier        |\n"
                    "+------------------------------------+         +-------------------------------------+\n"
                    "| - db_path: Path                    |         | - models_dir: Path                  |\n"
                    "| - conn: sqlite3.Connection         |         | - primary_pipeline: Pipeline        |\n"
                    "+------------------------------------+         | - UNCERTAINTY_THRESHOLD = 0.30      |\n"
                    "| + init_db(): void                  |         +-------------------------------------+\n"
                    "| + create_complaint(data): int      |         | + train_and_evaluate(): dict        |\n"
                    "| + get_complaint_by_id(id): dict    |         | + predict(text, thresh): dict       |\n"
                    "| + update_status(id, status): bool  |         | + get_metrics(): dict               |\n"
                    "| + save_duplicate_detection(): int  |         +-------------------------------------+\n"
                    "| + save_embedding(id, vec): void    |                            ^\n"
                    "| + get_hotspot_data(): list         |                            |\n"
                    "+------------------------------------+                            |\n"
                    "                  ^                                               |\n"
                    "                  | Uses                                          | Ingests\n"
                    "+-----------------+------------------+         +------------------+------------------+\n"
                    "|     BengaluruDuplicateService      |         |      ExplainableAIService           |\n"
                    "+------------------------------------+         +-------------------------------------+\n"
                    "| - similarity_threshold: float = 0.7|         | - DOMAIN_LEXICONS: dict             |\n"
                    "| - max_geo_meters: float = 800.0    |         | - URGENCY_TRIGGERS: dict            |\n"
                    "+------------------------------------+         +-------------------------------------+\n"
                    "| + encode_text(text): ndarray       |         | + explain_complaint(desc, cat): dict|\n"
                    "| + haversine_dist(lat1,lon1..): float         | + get_token_weights(tokens): dict   |\n"
                    "| + evaluate_pair(compA, compB): dict|         +-------------------------------------+\n"
                    "| + find_duplicates_for_complaint()  |                            ^\n"
                    "+------------------------------------+                            |\n"
                    "                  ^                                               |\n"
                    "                  |                                               |\n"
                    "+-----------------+------------------+         +------------------+------------------+\n"
                    "|       ImageAnalysisService         |         |        MultilingualService          |\n"
                    "+------------------------------------+         +-------------------------------------+\n"
                    "| - MAX_IMAGE_DIM = 1200             |         | - KANNADA_UNICODE_RANGE             |\n"
                    "| - CATEGORY_MAPPING: dict           |         | - KANGLISH_MAPPINGS: dict           |\n"
                    "+------------------------------------+         +-------------------------------------+\n"
                    "| + extract_visual_features(img):dict|         | + detect_language(text): dict       |\n"
                    "| + classify_image_heuristics(): dict|         | + normalize_to_english(text): str   |\n"
                    "| + analyze_image(source): dict      |         | + generate_citizen_summary(): dict  |\n"
                    "+------------------------------------+         +-------------------------------------+"
                )
            },
            {
                "num": "5.3",
                "title": "ER Diagram",
                "content": [
                    "The relational schema of CivicSense AI is implemented in SQLite 3, comprising seven normalized tables designed with explicit foreign-key constraints and optimized covering indexes:",
                    "1. `users`: Stores user identity, authentication hashes, contact information, department assignment, and role (`citizen`, `officer`, `admin`).",
                    "2. `complaints`: The central master table storing complaint attributes, geographical coordinates, municipal categorization, priority tiers, department assignment, image attachments, and resolution details.",
                    "3. `complaint_history`: An append-only audit trail logging every lifecycle state transition, previous and new status, updating officer ID, and timestamped remarks.",
                    "4. `duplicate_detections`: Records all suspected duplicate complaint pairs, semantic similarity scores, geographic distances, location match levels, and administrative merge decisions.",
                    "5. `complaint_embeddings`: Stores dense text vector embeddings serialized as JSON arrays alongside model metadata to eliminate redundant vectorization computations.",
                    "6. `datasets`: Catalogs uploaded external municipal datasets with metadata (row count, coordinate validity, date coverage).",
                    "7. `analysis_history`: Records analytical query runs and parameter configurations for administrative auditing."
                ],
                "diagram": (
                    "+------------------------------------------------------------------------------------+\n"
                    "|                         ENTITY-RELATIONSHIP MODEL - CIVICSENSE AI                  |\n"
                    "|                                                                                    |\n"
                    "|  +--------------------+             1:N              +--------------------------+  |\n"
                    "|  |       USERS        |----------------------------->|        COMPLAINTS        |  |\n"
                    "|  +--------------------+                              +--------------------------+  |\n"
                    "|  | PK  id             |                              | PK  id                   |  |\n"
                    "|  |     email (UQ)     |                              |     tracking_number (UQ) |  |\n"
                    "|  |     fullname       |                              | FK  citizen_id           |  |\n"
                    "|  |     department     |                              |     title, description   |  |\n"
                    "|  |     role           |                              |     category, priority   |  |\n"
                    "|  |     password_hash  |                              |     department, borough  |  |\n"
                    "|  |     created_at     |                              |     address, lat, lon    |  |\n"
                    "|  +--------------------+                              |     image_filename       |  |\n"
                    "|            |                                         |     status               |  |\n"
                    "|            | 1:N                                     | FK  assigned_officer_id  |  |\n"
                    "|            v                                         |     created_at           |  |\n"
                    "|  +--------------------+                              +--------------------------+  |\n"
                    "|  | COMPLAINT_HISTORY  |                                    |              |        |\n"
                    "|  +--------------------+                                    | 1:N          | 1:1    |\n"
                    "|  | PK  id             |                                    |              |        |\n"
                    "|  | FK  complaint_id   |<-----------------------------------+              |        |\n"
                    "|  |     previous_status|                                                   |        |\n"
                    "|  |     new_status     |                                                   v        |\n"
                    "|  | FK  updated_by     |                                     +-------------------+  |\n"
                    "|  |     remarks        |                                     |COMPLAINT_EMBEDDING|  |\n"
                    "|  |     created_at     |                                     +-------------------+  |\n"
                    "|  +--------------------+                                     | PK,FK complaint_id|  |\n"
                    "|                                                             |      embedding_json| |\n"
                    "|  +--------------------+             1:N                     |      model_name   |  |\n"
                    "|  |DUPLICATE_DETECTIONS|<------------------------------------+      created_at   |  |\n"
                    "|  +--------------------+                                     +-------------------+  |\n"
                    "|  | PK  id             |\n"
                    "|  | FK  complaint_id   |\n"
                    "|  | FK  matched_comp_id|\n"
                    "|  |     similarity_score (0.0 to 1.0)\n"
                    "|  |     geo_distance_meters\n"
                    "|  |     location_match_level\n"
                    "|  |     review_status ('Possible Duplicate', etc.)\n"
                    "|  |     admin_decision ('Pending', 'Merged', 'Rejected')\n"
                    "+------------------------------------------------------------------------------------+"
                )
            }
        ]
    },
    {
        "id": "6",
        "title": "CHAPTER 6 – IMPLEMENTATION",
        "sections": [
            {
                "num": "6.1",
                "title": "Modules",
                "content": [
                    "CivicSense AI comprises sixteen cohesive, modular subsystems operating synergistically:",
                    "1. Authentication and Authorization Module: Implements PBKDF2/scrypt password hashing, session serialization, and role-based route decorators (`login_required`, `citizen_required`, `officer_required`).",
                    "2. Citizen Dashboard Module: Provides an interactive interface displaying personal complaint metrics (total, open, resolved), recent submission histories, and direct navigation to tracking views.",
                    "3. Complaint Submission Module: Handles multi-part web forms and REST payloads, capturing textual descriptions, ward selections, GPS coordinates, and photographic evidence with validation.",
                    "4. NLP and Multilingual Understanding Module: Inspects text script (English, native Kannada Unicode U+0C80–U+0CFF, and Kanglish), performing token normalization, stopword filtering, and Kannada civic phrase translation.",
                    "5. Complaint Classification Module: Executes TF-IDF n-gram feature extraction and balanced multinomial Logistic Regression classification into 6 Bengaluru civic categories with uncertainty flagging below 0.30.",
                    "6. Priority Prediction Module: Combines textual urgency features, safety hazard keywords (e.g., 'crater', 'sparking', 'burst'), and infrastructure proximity into a 4-tier urgency triage model.",
                    "7. Semantic Duplicate Detection Module: Computes dense text vector cosine similarity, verifies category compatibility, and calculates Haversine geographic distance [5], flagging proximate duplicates within 800m.",
                    "8. Department Routing Module: Implements the municipal routing matrix mapping categories to configured Bengaluru departments (BBMP Roads, BBMP SWM, BWSSB [15], BESCOM, BTP) with SLA target hours.",
                    "9. Image-Based Civic Issue Analysis Module: Executes PIL and NumPy heuristic feature extraction on uploaded photos, analyzing asphalt cavity depression, color dispersion, and edge gradient densities.",
                    "10. AI Resolution Assistant Module: Connects to Groq API (LLaMA-3.3-70B-Versatile) with deterministic domain fallback to generate root-cause analyses, step-by-step SOPs, required equipment, and citizen notices.",
                    "11. Explainable AI (XAI) [6] Module: Transparently extracts token-level TF-IDF weights and municipal hazard markers, rendering visual attribution cards for reviewing officers.",
                    "12. Complaint Tracking Module: Provides secure, tracking-number-based lifecycle visualization for citizens with timestamped status logs and bilingual plain-language summaries.",
                    "13. Admin Dashboard Module: Delivers centralized governance metrics, KPI cards (total complaints, resolution rates, average turnaround), and filterable master complaint tables.",
                    "14. Analytics and Hotspot Mapping Module: Renders interactive OpenStreetMap / Leaflet.js maps displaying DBSCAN spatial clusters and severity-coded geographic pins across Bengaluru.",
                    "15. Trend Prediction Module: Computes 7-day and 14-day rolling complaint velocity models, detecting emerging municipal issue surges and locality backlog risks.",
                    "16. Security and Data Management Module: Enforces in-memory sliding-window rate limiting (60 req/min), cryptographic CSRF token validation, upload magic-byte verification, and database covering index management."
                ]
            },
            {
                "num": "6.2",
                "title": "Algorithms",
                "content": [
                    "This section details the mathematical foundations and concrete algorithmic pseudocode executed within the CivicSense AI production codebase.",
                    "Algorithm 1: Multilingual NLP Complaint Classification (TF-IDF + Logistic Regression):",
                    "Input: Raw complaint description text $T$, confidence threshold $\\theta = 0.30$\n"
                    "Output: Predicted category $C^*$, calibrated confidence $P^*$, uncertainty status $S$\n"
                    "1. Detect language script: If text matches Kannada Unicode range [\\u0C80-\\u0CFF] or Kanglish dictionary, normalize to standardized civic tokens.\n"
                    "2. Preprocess text: Convert to lowercase, remove punctuation, strip non-informative stopwords while preserving negation tokens ('not', 'no') and hazard markers.\n"
                    "3. Compute TF-IDF feature vector: $\\mathbf{x} = \\text{TF-IDF}(T, \\text{ngram}=(1,2), \\text{max\\_features}=2500)$.\n"
                    "4. Predict class probability distribution using trained multinomial Logistic Regression: $P(y = c | \\mathbf{x}) = \\frac{\\exp(\\mathbf{w}_c^T \\mathbf{x} + b_c)}{\\sum_{j=1}^K \\exp(\\mathbf{w}_j^T \\mathbf{x} + b_j)}$.\n"
                    "5. Determine maximum probability: $c^* = \\arg\\max_c P(y = c | \\mathbf{x})$ and $P^* = \\max_c P(y = c | \\mathbf{x})$.\n"
                    "6. If $P^* < \\theta$, set $C^* = \\text{'Needs manual review'}$ and $S = \\text{'Uncertain'}$; otherwise $C^* = c^*$ and $S = \\text{'Predicted'}$.\n"
                    "7. Return $C^*, P^*, S$, and sorted class probabilities.",
                    "Algorithm 2: Context-Aware Priority Triage Prediction:",
                    "Input: Complaint text $T$, category $C$, locality $L$\n"
                    "Output: Priority level $\\Pi \\in \\{\\text{Low, Medium, High, Critical}\\}$, explanation rationale $R$\n"
                    "1. Extract urgency keyword frequency: search for critical danger lexicons ('live wire', 'open manhole', 'pipeline burst', 'major accident').\n"
                    "2. Extract contextual risk markers: school zones, hospital proximity, arterial road junctions.\n"
                    "3. Compute composite urgency score: $U = w_1 \\cdot \\text{ML\\_Score}(T) + w_2 \\cdot \\text{HazardDensity}(T) + w_3 \\cdot \\text{VulnerabilityScore}(L)$.\n"
                    "4. Assign priority tier:\n"
                    "   - If $U \\ge 0.80$ or explicit critical hazard matched: $\\Pi = \\text{Critical}$, SLA = 12h.\n"
                    "   - Else if $U \\ge 0.60$: $\\Pi = \\text{High}$, SLA = 24h.\n"
                    "   - Else if $U \\ge 0.35$: $\\Pi = \\text{Medium}$, SLA = 48h.\n"
                    "   - Else: $\\Pi = \\text{Low}$, SLA = 96h.\n"
                    "5. Generate safety disclaimer for Critical cases: 'Emergency triage notice: Field verification required immediately.'\n"
                    "6. Return $\\Pi$ and structured feature rationale $R$.",
                    "Algorithm 3: Geospatial Semantic Duplicate Detection (Embedding + Haversine):",
                    "Input: New complaint $A = (D_A, C_A, \\text{lat}_A, \\text{lon}_A)$, Existing complaints $\\{B_i\\}$, max distance $R_{\\max} = 800\\text{m}$, sim threshold $\\tau = 0.70$\n"
                    "Output: List of duplicate candidate matches $M$\n"
                    "1. Generate normalized text embedding: $\\mathbf{v}_A = \\text{Encode}(D_A)$ such that $\\|\\mathbf{v}_A\\|_2 = 1.0$.\n"
                    "2. For each existing complaint $B_i$:\n"
                    "   a. Compute semantic cosine similarity: $S_{\\text{text}} = \\mathbf{v}_A \\cdot \\mathbf{v}_{B_i} = \\sum_k v_{A,k} v_{B_i,k}$.\n"
                    "   b. Verify category compatibility: check if $C_A$ and $C_{B_i}$ belong to overlapping municipal domains.\n"
                    "   c. If both complaints have valid GPS coordinates $(\\text{lat}, \\text{lon})$:\n"
                    "      i. Compute Haversine distance in meters:\n"
                    "         $d = 2 R_E \\arcsin \\sqrt{\\sin^2\\left(\\frac{\\Delta \\phi}{2}\\right) + \\cos(\\phi_A)\\cos(\\phi_B)\\sin^2\\left(\\frac{\\Delta \\lambda}{2}\\right)}$\n"
                    "         where $R_E = 6,371,000\\text{m}$, $\\Delta \\phi = \\text{rad}(\\text{lat}_B - \\text{lat}_A)$, $\\Delta \\lambda = \\text{rad}(\\text{lon}_B - \\text{lon}_A)$.\n"
                    "      ii. If $d > R_{\\max}$: classify as 'DIFFERENT_LOCATION' and mark 'Not a Duplicate' (Strict spatial rule).\n"
                    "      iii. Else if $d \\le R_{\\max}$ and $S_{\\text{text}} \\ge \\tau$: classify as 'Possible Duplicate' within distance $d$.\n"
                    "   d. Else if GPS missing on either: mark as 'Possible textual match requiring manual verification'.\n"
                    "3. Compute multi-factor combined score: $S_{\\text{comb}} = 0.50 S_{\\text{text}} + 0.30 S_{\\text{geo}} + 0.20 S_{\\text{cat}}$.\n"
                    "4. Sort matches descending by similarity and return top candidates.",
                    "Algorithm 4: Heuristic Computer Vision Feature Extraction (PIL + NumPy):",
                    "Input: Uploaded image source $I$, max dimension $D_{\\max} = 1200$\n"
                    "Output: Visual feature dictionary $F$, suggested category $C_v$, suggested severity $V$\n"
                    "1. Load and normalize image: Decode via PIL, convert to 8-bit RGB color space. If $\\max(W, H) > D_{\\max}$, downsample with Lanczos resampling to prevent memory exhaustion.\n"
                    "2. Convert pixel matrix to floating-point NumPy array: $\\mathbf{A} \\in \\mathbb{R}^{H \\times W \\times 3}$.\n"
                    "3. Compute ITU-R BT.601 grayscale luminance: $Y = 0.299 A_R + 0.587 A_G + 0.114 A_B$.\n"
                    "4. Compute color channel dispersion: $D_{\\text{color}} = \\frac{1}{HW} \\sum_{i,j} (|A_R - A_G| + |A_G - A_B|)$. High values indicate multicolored plastic/garbage refuse.\n"
                    "5. Compute Sobel-like edge gradient magnitudes: $\\nabla_x = Y[:, 1:] - Y[:, :-1]$, $\\nabla_y = Y[1:, :] - Y[:-1, :]$, $|\\nabla| = \\sqrt{\\nabla_x^2 + \\nabla_y^2}$.\n"
                    "6. Calculate dark depression cavity ratio: threshold pixels where $Y < \\bar{Y} - 1.2 \\sigma_Y$. High concentration surrounded by asphalt tones indicates road pothole craters.\n"
                    "7. Evaluate asphalt consistency mask: pixels where $30 < Y < 150$ and $|A_R - A_G| < 22$ and $|A_G - A_B| < 22$.\n"
                    "8. Evaluate nocturnal scene: If $\\bar{Y} < 60.0$, evaluate street lighting outages.\n"
                    "9. Synthesize scores across issue categories (pothole, garbage, damaged road, streetlight) and output top prediction with visual reasoning."
                ]
            },
            {
                "num": "6.3",
                "title": "Screenshots",
                "content": [
                    "The CivicSense AI web application provides a comprehensive suite of responsive interfaces verified on the active running instance at `http://127.0.0.1:5000`:",
                    "1. Official Authentication View (`/login`): Clean municipal portal supporting secure authentication for officers and administrators with CSRF security tokens and error feedback.",
                    "2. Citizen Registration & Login (`/citizen/register`, `/citizen/login`): Dedicated onboarding console for Bengaluru residents capturing full name, email, and password.",
                    "3. Citizen Dashboard (`/citizen/dashboard`): Resident command center presenting statistical summary tiles (Active Complaints, Under Review, Resolved) and direct tracking cards.",
                    "4. Complaint Submission Interface (`/citizen/submit-complaint`): Multi-field intake form with real-time text analysis, Bengaluru ward selection dropdowns, GPS map coordinate pickers, and photographic file attachment.",
                    "5. Real-Time Pre-Submission AI Insight Card: Dynamic card previewing predicted category, estimated priority urgency, and duplicate advisory warnings before final database commit.",
                    "6. Photographic Image Analysis Preview: Modal displaying extracted PIL/NumPy visual features, asphalt cavity indicators, and suggested municipal classification.",
                    "7. Public Complaint Tracking Console (`/track`): Citizen status lookup interface rendering timestamped timeline steps (Submitted, In Review, Assigned, Work in Progress, Resolved) alongside plain-language bilingual summaries.",
                    "8. Administrator Management Console (`/dashboard`): Comprehensive analytical dashboard featuring high-level KPIs, 6-category distribution donut charts, and priority breakdowns.",
                    "9. Officer Complaint Resolution Console (`/admin/complaints`): Filterable resolution workbench allowing departmental engineers to inspect grievances, update lifecycle stages, and record official notes.",
                    "10. Explainable AI (XAI) [6] Inspection Panel: Administrative view rendering token-level TF-IDF importance scores and municipal hazard drivers justifying AI triage decisions.",
                    "11. Geospatial Hotspot Map (`/hotspots`): Interactive Leaflet.js / OpenStreetMap console plotting DBSCAN density clusters, core coordinate clusters, and outlier noise records across Bengaluru wards.",
                    "12. Predictive Issue Trends & Forecasting (`/trends`): Visual velocity dashboard projecting 7-day and 14-day grievance trajectories and highlighting emerging ward-level risks."
                ]
            }
        ]
    },
    {
        "id": "7",
        "title": "CHAPTER 7 – SOFTWARE TESTING",
        "sections": [
            {
                "num": "7.1",
                "title": "Types of Testing Conducted",
                "content": [
                    "A disciplined, multi-layered quality assurance methodology was executed to validate the operational stability, algorithmic correctness, and security posture of CivicSense AI:",
                    "1. Unit Testing: Verified discrete service methods, mathematical calculations (Haversine spherical distance), NLP token preprocessing, image feature extraction functions, and database CRUD operations in complete isolation.",
                    "2. Integration Testing: Validated cross-module interaction pipelines, such as complaint submission triggering synchronous NLP classification, priority estimation, duplicate database queries, and department SLA assignments.",
                    "3. Functional End-to-End Testing: Executed complete simulated user journeys for both citizens (Register -> Login -> Submit Complaint -> Duplicate Warning -> Track -> Status Update -> Resolution) and municipal officers (Login -> Review -> XAI Inspection -> SOP Generation -> Status Update).",
                    "4. Security & Hardening Testing: Assessed input validation, file upload security (rejecting spoofed MIME types, oversized images, and executable binaries), CSRF token enforcement on state-modifying requests, in-memory sliding-window rate limiting, and defensive HTTP security headers.",
                    "5. Regression Testing: Repeatedly executed the full automated test suite following schema migrations, index additions, and Phase 6/7 feature developments to guarantee zero breakage of legacy functionality."
                ]
            },
            {
                "num": "7.2",
                "title": "Test Cases",
                "content": [
                    "Table 7.1 outlines twenty-five representative test cases selected from the comprehensive 176-test automated verification suite:"
                ],
                "table": {
                    "caption": "Table 7.1: Comprehensive System Test Execution Matrix",
                    "headers": ["Test ID", "Test Scenario / Objective", "Test Input / Conditions", "Expected Output", "Actual Output", "Status"],
                    "rows": [
                        ["TC-AUTH-01", "Citizen User Registration", "Valid email, fullname, password", "Account created with 'citizen' role; redirected", "Account created; role='citizen'; HTTP 302", "PASS"],
                        ["TC-AUTH-02", "Officer Role Authentication", "Official credentials (officer.reviewer)", "Session established with 'officer' role", "Session user_role='officer'; HTTP 302", "PASS"],
                        ["TC-AUTH-03", "Unauthorized Admin Access", "Unauthenticated request to /admin/complaints", "Request blocked; redirected to /login", "HTTP 302 to /login with flash message", "PASS"],
                        ["TC-NLP-01", "Pothole Complaint Categorization", "'Deep pothole near Silk Board junction'", "Category: 'Roads and Potholes'; Conf > 0.40", "Category: 'Roads and Potholes'; Conf = 0.58", "PASS"],
                        ["TC-NLP-02", "Garbage Dump Categorization", "'Garbage pile overflowing on 100ft road'", "Category: 'Garbage and Waste'; Conf > 0.40", "Category: 'Garbage and Waste'; Conf = 0.62", "PASS"],
                        ["TC-NLP-03", "Kannada Script Complaint Intake", "'ರಸ್ತೆಯಲ್ಲಿ ದೊಡ್ಡ ಗುಂಡಿ ಬಿದ್ದಿದೆ'", "Normalized token 'pothole'; Category: Roads", "Correctly mapped to 'Roads and Potholes'", "PASS"],
                        ["TC-NLP-04", "Kanglish Romanized Complaint", "'Rasteyalli dodda gundi ide accident agatte'", "Kanglish lexicons mapped; Category: Roads", "Predicted 'Roads and Potholes'", "PASS"],
                        ["TC-NLP-05", "Low Confidence Uncertainty Triage", "'Something looks strange on the pavement'", "Confidence < 0.30; Status: 'Needs manual review'", "Flagged: 'Needs manual review'", "PASS"],
                        ["TC-PRIO-01", "Critical Urgency Hazard Triage", "'Live electrical wire snapped near school'", "Priority: 'Critical'; SLA: 12h; Emergency notice", "Priority='Critical'; Emergency flag=True", "PASS"],
                        ["TC-PRIO-02", "Routine Low Urgency Triage", "'Street sign lettering slightly faded'", "Priority: 'Low'; SLA: 96h", "Priority='Low'; SLA=96h", "PASS"],
                        ["TC-DUP-01", "Proximate Semantic Duplicate", "Similar text in Indiranagar within 150m", "review_status='Possible Duplicate'; is_dup=True", "Detected within 150m; flagged duplicate", "PASS"],
                        ["TC-DUP-02", "Identical Text in Different Boroughs", "Same complaint in Whitefield vs Jayanagar", "review_status='Not a Duplicate' (Spatial rule)", "Classified 'Not a Duplicate'; distance > 10km", "PASS"],
                        ["TC-DUP-03", "Missing Location Duplicate Check", "High text similarity but GPS missing", "review_status='Possible Duplicate' (Manual rev)", "Flagged: 'Possible textual match'", "PASS"],
                        ["TC-ROUT-01", "BBMP Road Infrastructure Routing", "Category: 'Roads and Potholes'", "Department: 'BBMP Major Roads & Infrastructure'", "Routed to BBMP Major Roads", "PASS"],
                        ["TC-ROUT-02", "BESCOM Electrical Routing", "Category: 'Streetlights'", "Department: 'BESCOM - Bangalore Electricity'", "Routed to BESCOM", "PASS"],
                        ["TC-IMG-01", "Pothole Photo Feature Analysis", "Synthetic dark cavity image on gray asphalt", "detected_issue='pothole'; suggested='Roads'", "Pothole detected; suggested='Roads'", "PASS"],
                        ["TC-IMG-02", "Garbage Photo Color Dispersion", "High inter-channel dispersion (>20) image", "detected_issue='garbage'; suggested='Garbage'", "Garbage detected; High severity", "PASS"],
                        ["TC-IMG-03", "Night Streetlight Photo Analysis", "Low mean luminance (<40) image", "detected_issue='streetlight'; night=True", "Streetlight blackout detected", "PASS"],
                        ["TC-IMG-04", "Corrupt Image Payload Ingestion", "Malformed byte stream with .jpg extension", "Safe error handling; no server crash", "HTTP 400; graceful error payload", "PASS"],
                        ["TC-XAI-01", "Feature Token Attribution", "Complaint regarding water pipe leakage", "Token weights highlight 'leakage', 'water'", "Extracted positive weights for 'water','pipe'", "PASS"],
                        ["TC-GROQ-01", "AI Resolution Assistant Fallback", "Groq API key empty or simulated network drop", "Deterministic domain fallback SOP returned", "Deterministic SOP rendered with 5 steps", "PASS"],
                        ["TC-SEC-01", "CSRF Protection Validation", "POST /login without valid csrf_token", "HTTP 400 Bad Request; CSRF failure", "HTTP 400; CSRF Validation Failed", "PASS"],
                        ["TC-SEC-02", "Rate Limiting Enforcement", "65 rapid requests to /api/predict-category", "HTTP 429 Rate Limited after 60 requests", "HTTP 429 returned on request 61; retry-after", "PASS"],
                        ["TC-SEC-03", "Security Headers Enforcement", "GET / request inspection", "Headers: nosniff, SAMEORIGIN, X-XSS present", "All defensive HTTP headers verified present", "PASS"],
                        ["TC-E2E-01", "Citizen to Officer Workflow", "Complete lifecycle submission to resolution", "Complaint transitions through all states", "Lifecycle completed; history logged; BLR ID", "PASS"]
                    ]
                }
            },
            {
                "num": "7.3",
                "title": "Test Results and Analysis",
                "content": [
                    "The automated test suite was executed across all test files using Python's test runner. The exact verification results are recorded below:",
                    "Execution Summary:",
                    "- Total Discovered Automated Test Cases: 176",
                    "- Tests Passed: 176 (100.0%)",
                    "- Tests Failed: 0 (0.0%)",
                    "- Errors Encountered: 0 (0.0%)",
                    "- Total Execution Duration: 25.205 seconds",
                    "- Test Runner Output: `Ran 176 tests in 25.205s - OK`",
                    "Distribution of Test Cases Across Test Modules:",
                    "- Authentication & Database Service: 19 tests",
                    "- Phase 1 Complaints & Forms: 16 tests",
                    "- Phase 2 Bengaluru NLP Category Classification: 11 tests",
                    "- Phase 2 Priority Prediction & Urgency Triage: 10 tests",
                    "- Phase 3 Core Service Modules: 13 tests",
                    "- Phase 4 Citizen Dashboard & Triage Workflows: 11 tests",
                    "- Phase 5 Dashboard Analytics & Benchmarks: 14 tests",
                    "- Phase 6 Multilingual Understanding (EN/KN/Kanglish): 7 tests",
                    "- Phase 6 Heuristic Image Analysis (PIL/NumPy): 4 tests",
                    "- Phase 6 Explainable AI (XAI) [6] Attributions: 2 tests",
                    "- Phase 6 Improved Semantic Duplicate Detection: 2 tests",
                    "- Phase 6 Flask REST & API Routes: 4 tests",
                    "- Phase 7 Security Hardening, MIME & Rate Limiting: 10 tests",
                    "- Phase 7 End-to-End Citizen & Admin Journeys: 2 tests",
                    "- AI Explanation Unit Tests: 10 tests",
                    "- Geospatial Hotspot Service Tests: 9 tests",
                    "- Data Processing & Ingestion Tests: 8 tests",
                    "- Dashboard Integration Tests: 8 tests",
                    "- Bengaluru Dataset & NLP Baseline Tests: 10 tests",
                    "- Frontend & Web Route Tests: 5 tests",
                    "- Department Resolution Assistant Tests: 1 test",
                    "Technical Limitations & Boundaries:",
                    "1. Image Analysis Methodology: Image recognition operates exclusively via algorithmic heuristic feature extraction (PIL and NumPy analysis of asphalt depression, color dispersion, and edge gradients). It is not a trained deep-learning convolutional neural network (CNN) or YOLO object detector. Performance is optimal for distinct road cavities and surface litter but cannot detect nuanced structural defects.",
                    "2. External Service Fallback: The Groq LLaMA-3.3-70B integration requires an active external API key and internet connectivity. In air-gapped or offline environments, the system falls back seamlessly to deterministic rule-based SOP templates.",
                    "3. Departmental Integration Scope: Department routing maps complaints to configured and proposed municipal bodies (BBMP, BWSSB [15], BESCOM, BTP) according to municipal jurisdiction matrices. It does not establish live production API linkages with official government backends."
                ]
            }
        ]
    },
    {
        "id": "8",
        "title": "CHAPTER 8 – CONCLUSION",
        "sections": [
            {
                "num": "8.1",
                "title": "Conclusion",
                "content": [
                    "The CivicSense AI project successfully demonstrates the design, implementation, and empirical verification of an intelligent public complaint analysis and civic decision-support platform tailored for contemporary municipal governance in Bengaluru.",
                    "By bridging the critical gap between passive civic reporting portals and actionable administrative workflows, the system realizes significant technical and operational achievements:",
                    "1. Automated Multilingual Intake: The integration of TF-IDF n-gram vectorization with calibrated multinomial Logistic Regression enables rapid, accurate classification of citizen grievances across six core municipal categories, natively supporting English, Kannada script, and Romanized Kanglish.",
                    "2. Context-Aware Priority Triage: The urgency triage engine moves beyond static or inflated self-reported priorities, dynamically evaluating textual danger markers and public infrastructure vulnerabilities to prioritize life-threatening emergencies.",
                    "3. Geospatial Duplicate Elimination: The hybrid deduplication framework successfully resolves the problem of complaint inflation by combining dense vector embeddings with spherical Haversine distance (Sinnott [5]) constraints, guaranteeing that incidents occurring in different localities are never mistakenly merged.",
                    "4. Explainable AI and Public Transparency: The implementation of token feature attribution provides municipal officers with verifiable justifications for machine learning predictions, while bilingual plain-language summaries keep citizens informed throughout the resolution lifecycle.",
                    "5. Lightweight Architectural Efficiency: By employing heuristic computer vision via PIL/NumPy and deterministic offline fallbacks for generative AI services, the system achieves sub-100ms response times without requiring expensive GPU infrastructure.",
                    "6. Verified Production Integrity: The robust architectural design is validated through 176 automated test cases achieving a 100% pass rate, coupled with comprehensive production security controls including CSRF protection, sliding-window rate limiting, and defensive HTTP headers.",
                    "In conclusion, CivicSense AI provides a practical, auditable, and academically rigorous blueprint for next-generation smart city administrative platforms."
                ]
            }
        ]
    },
    {
        "id": "9",
        "title": "CHAPTER 9 – FUTURE ENHANCEMENTS",
        "sections": [
            {
                "num": "9.1",
                "title": "Future Enhancements",
                "content": [
                    "While CivicSense AI achieves all defined engineering and academic objectives, several promising directions exist for future expansion in municipal production environments:",
                    "1. Trained Deep-Learning Computer Vision: The current heuristic PIL/NumPy feature extraction engine can be enhanced by training and deploying dedicated Convolutional Neural Networks (CNNs) or lightweight object detection models (such as YOLOv8-Nano) fine-tuned on localized Indian road defect datasets, enabling bounding-box localization of potholes, garbage piles, and debris.",
                    "2. Official Municipal System API Integration: Establish production API connectors with municipal enterprise systems, such as BBMP's Sahaaya 2.0 portal, BWSSB water monitoring systems, and BESCOM [16] electrical SCADA grids, enabling automated bi-directional ticket synchronization.",
                    "3. Multilingual Speech-to-Text Complaint Submission: Integrate localized automatic speech recognition (ASR) models (such as Whisper or AI4Bharat models) to allow citizens to dictate complaints verbally in Kannada, Kannada dialects, or English via mobile telephony or audio file uploads.",
                    "4. Native Mobile Application: Develop cross-platform mobile clients (Flutter or React Native) featuring offline complaint drafting, automatic device GPS tagging, camera hardware integration, and push notifications for status updates.",
                    "5. Advanced Spatio-Temporal Graph Analytics: Implement Graph Neural Networks (GNNs) modeling Bengaluru's road networks and drainage topologies to predict cascading infrastructure failures (e.g., predicting road waterlogging based on upstream drainage blockages and rainfall telemetry).",
                    "6. Automated Resolution Verification via Post-Repair Photos: Deploy comparative visual feature verification requiring field engineers to upload post-repair photographs, automatically validating that pothole cavities have been filled or garbage cleared before ticket closure."
                ]
            }
        ]
    }
]

REFERENCES = [
    {
        "id": "1",
        "citation": "Bruhat Bengaluru Mahanagara Palike (BBMP). 'Annual Administrative and Infrastructure Report 2024–2025.' Government of Karnataka, Bengaluru, India, 2025."
    },
    {
        "id": "2",
        "citation": "Pedregosa, F., Varoquaux, G., Gramfort, A., Michel, V., Thirion, B., Grisel, O., et al. 'Scikit-learn: Machine Learning in Python.' Journal of Machine Learning Research, vol. 12, pp. 2825–2830, 2011."
    },
    {
        "id": "3",
        "citation": "Salton, G., and Buckley, C. 'Term-weighting approaches in automatic text retrieval.' Information Processing & Management, vol. 24, no. 5, pp. 513–523, 1988."
    },
    {
        "id": "4",
        "citation": "Ester, M., Kriegel, H. P., Sander, J., and Xu, X. 'A density-based algorithm for discovering clusters in large spatial databases with noise.' In Proceedings of the 2nd International Conference on Knowledge Discovery and Data Mining (KDD-96), pp. 226–231, 1996."
    },
    {
        "id": "5",
        "citation": "Sinnott, R. W. 'Virtues of the Haversine.' Sky and Telescope, vol. 68, no. 2, p. 159, 1984."
    },
    {
        "id": "6",
        "citation": "Ribeiro, M. T., Singh, S., and Guestrin, C. '\"Why Should I Trust You?\": Explaining the Predictions of Any Classifier.' In Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining, pp. 1135–1144, 2016."
    },
    {
        "id": "7",
        "citation": "Touvron, H., Martin, L., Stone, K., Albert, P., Almahairi, A., Babaei, Y., et al. 'Llama 2: Open Foundation and Fine-Tuned Chat Models.' arXiv preprint arXiv:2307.09288, 2023."
    },
    {
        "id": "8",
        "citation": "Grinberg, M. 'Flask Web Development: Developing Web Applications with Python.' 2nd ed., O'Reilly Media, Sebastopol, CA, 2018."
    },
    {
        "id": "9",
        "citation": "Owens, M., and Allen, G. 'The Definitive Guide to SQLite.' 2nd ed., Apress, New York, NY, 2010."
    },
    {
        "id": "10",
        "citation": "McKinney, W. 'Data Analysis with Pandas.' In Python for Data Analysis, O'Reilly Media, Sebastopol, CA, 2022."
    },
    {
        "id": "11",
        "citation": "Van der Walt, S., Colbert, S. C., and Varoquaux, G. 'The NumPy Array: A Structure for Efficient Numerical Computation.' Computing in Science & Engineering, vol. 13, no. 2, pp. 22–30, 2011."
    },
    {
        "id": "12",
        "citation": "Clark, A. 'Pillow: The Friendly PIL Fork.' Python Software Foundation, Documentation and Releases, 2024. Available: https://python-pillow.org/"
    },
    {
        "id": "13",
        "citation": "Open Web Application Security Project (OWASP). 'OWASP Top 10 Web Application Security Risks.' OWASP Foundation, 2021. Available: https://owasp.org/Top10/"
    },
    {
        "id": "14",
        "citation": "Reimers, N., and Gurevych, I. 'Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks.' In Proceedings of the 2019 Conference on Empirical Methods in Natural Language Processing (EMNLP), pp. 3982–3992, 2019."
    },
    {
        "id": "15",
        "citation": "Bangalore Water Supply and Sewerage Board (BWSSB). 'Comprehensive Water Supply and Sewerage Master Plan for BBMP Areas.' Government of Karnataka, 2023."
    },
    {
        "id": "16",
        "citation": "Bangalore Electricity Supply Company Limited (BESCOM). 'Standard Operating Procedures for Urban Distribution Network Fault Redressal.' BESCOM Technical Circulars, 2024."
    },
    {
        "id": "17",
        "citation": "Fielding, R. T. 'Architectural Styles and the Design of Network-based Software Architectures.' Doctoral dissertation, University of California, Irvine, 2000."
    },
    {
        "id": "18",
        "citation": "Sommerville, I. 'Software Engineering.' 10th ed., Pearson Education, London, UK, 2016."
    }
]

print("Loaded all report data successfully.")
