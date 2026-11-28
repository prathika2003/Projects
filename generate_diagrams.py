# -*- coding: utf-8 -*-
"""
CivicSense AI - Graphical Diagram Generator
Generates high-resolution (300 DPI) academic diagrams using Matplotlib:
- fig_4_1_architecture.png
- fig_4_2_workflow.png
- fig_5_1_use_case.png
- fig_5_2_class_diagram.png
- fig_5_3_er_diagram.png
"""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from pathlib import Path

OUT_DIR = Path(r"C:\Users\prath\OneDrive\Desktop\project\CivicSense_AI\figures")
OUT_DIR.mkdir(parents=True, exist_ok=True)

NAVY = "#1A365D"
BLUE = "#2B6CB0"
LIGHT_BLUE = "#EBF8FF"
SLATE = "#2D3748"
LIGHT_GRAY = "#F7FAFC"
BORDER_GRAY = "#CBD5E0"
GREEN_BG = "#F0FFF4"
GREEN_BORDER = "#38A169"
AMBER_BG = "#FFFAF0"
AMBER_BORDER = "#D69E2E"

def draw_box(ax, x, y, w, h, title, items=None, bg=LIGHT_BLUE, edge=BLUE, title_color=NAVY, fontsize=8.5):
    box = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.05,rounding_size=0.12",
                                 facecolor=bg, edgecolor=edge, linewidth=1.4)
    ax.add_patch(box)
    if items:
        ax.text(x + w/2, y + h - 0.25, title, ha="center", va="top", fontsize=fontsize+1, fontweight="bold", color=title_color)
        ax.plot([x + 0.1, x + w - 0.1], [y + h - 0.45, y + h - 0.45], color=edge, linewidth=0.8)
        text_y = y + h - 0.60
        for item in items:
            ax.text(x + 0.12, text_y, item, ha="left", va="top", fontsize=fontsize-0.5, color=SLATE)
            text_y -= 0.22
    else:
        ax.text(x + w/2, y + h/2, title, ha="center", va="center", fontsize=fontsize, fontweight="bold", color=title_color)

def draw_arrow(ax, x1, y1, x2, y2, label=""):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="-|>,head_width=0.2,head_length=0.35", color=NAVY, lw=1.4))
    if label:
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        ax.text(mx + 0.1, my, label, fontsize=7.5, color=BLUE, fontweight="bold", va="center")

# -------------------------------------------------------------
# 1. System Architecture Diagram (Figure 4.1)
# -------------------------------------------------------------
def create_architecture_diagram():
    fig, ax = plt.subplots(figsize=(10, 7.5), dpi=300)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 8)
    ax.axis("off")

    ax.text(5, 7.75, "Figure 4.1: CivicSense AI 4-Tier System Architecture", ha="center", va="center", fontsize=12, fontweight="bold", color=NAVY)

    # Tier 1: Presentation Layer
    t1 = patches.FancyBboxPatch((0.3, 5.9), 9.4, 1.5, boxstyle="round,pad=0.05,rounding_size=0.1", facecolor="#EDF2F7", edgecolor=NAVY, lw=1.5)
    ax.add_patch(t1)
    ax.text(5, 7.22, "1. PRESENTATION LAYER (HTML5 / CSS3 / Bootstrap / JS / Leaflet / Chart.js)", ha="center", va="center", fontsize=9.5, fontweight="bold", color=NAVY)
    draw_box(ax, 0.5, 6.05, 2.8, 0.95, "Citizen Portal", ["- Submit Complaint", "- AI Insight Card", "- Live Tracking (/track)"], bg="white", fontsize=8)
    draw_box(ax, 3.6, 6.05, 2.8, 0.95, "Officer Console", ["- Complaint Review", "- XAI Token Rationale", "- AI SOP Assistant"], bg="white", fontsize=8)
    draw_box(ax, 6.7, 6.05, 2.8, 0.95, "Admin Analytics", ["- Hotspot Map (DBSCAN)", "- Velocity Trend Charts", "- Duplicate Audit"], bg="white", fontsize=8)

    draw_arrow(ax, 5, 5.85, 5, 5.45, "HTTPS / JSON REST / Web Forms")

    # Tier 2: Application & Controller Layer
    t2 = patches.FancyBboxPatch((0.3, 4.1), 9.4, 1.3, boxstyle="round,pad=0.05,rounding_size=0.1", facecolor=LIGHT_BLUE, edgecolor=BLUE, lw=1.5)
    ax.add_patch(t2)
    ax.text(5, 5.22, "2. APPLICATION & CONTROLLER LAYER (Flask 3.0.3 WSGI Factory)", ha="center", va="center", fontsize=9.5, fontweight="bold", color=NAVY)
    draw_box(ax, 0.5, 4.25, 2.8, 0.78, "Security & Auth", ["- RBAC Decorators", "- CSRF Token Guard"], bg="white", fontsize=8)
    draw_box(ax, 3.6, 4.25, 2.8, 0.78, "Traffic & Input Guard", ["- 60 req/min Limiter", "- MIME Magic-Byte Audit"], bg="white", fontsize=8)
    draw_box(ax, 6.7, 4.25, 2.8, 0.78, "Routing & APIs", ["- Web View Routes", "- /api/* Endpoints"], bg="white", fontsize=8)

    draw_arrow(ax, 5, 4.05, 5, 3.65, "Service Invocations")

    # Tier 3: Intelligent AI/ML Services Layer
    t3 = patches.FancyBboxPatch((0.3, 1.65), 9.4, 1.95, boxstyle="round,pad=0.05,rounding_size=0.1", facecolor=GREEN_BG, edgecolor=GREEN_BORDER, lw=1.5)
    ax.add_patch(t3)
    ax.text(5, 3.42, "3. INTELLIGENT AI / ML SERVICES LAYER (Python 3.12 / Scikit-learn / PIL / NumPy)", ha="center", va="center", fontsize=9.5, fontweight="bold", color="#22543D")
    draw_box(ax, 0.5, 2.55, 2.1, 0.72, "NLP Classifier\n(TF-IDF + LogReg)", bg="white", edge=GREEN_BORDER, fontsize=7.5)
    draw_box(ax, 2.8, 2.55, 2.1, 0.72, "Priority Triage\n(Urgency + Context)", bg="white", edge=GREEN_BORDER, fontsize=7.5)
    draw_box(ax, 5.1, 2.55, 2.1, 0.72, "Duplicate Engine\n(Cosine + Haversine)", bg="white", edge=GREEN_BORDER, fontsize=7.5)
    draw_box(ax, 7.4, 2.55, 2.1, 0.72, "Heuristic Vision\n(PIL + NumPy)", bg="white", edge=GREEN_BORDER, fontsize=7.5)

    draw_box(ax, 0.5, 1.75, 2.1, 0.72, "Department Router\n(BBMP/BWSSB/BESCOM)", bg="white", edge=GREEN_BORDER, fontsize=7.5)
    draw_box(ax, 2.8, 1.75, 2.1, 0.72, "Explainable AI\n(Token Attribution)", bg="white", edge=GREEN_BORDER, fontsize=7.5)
    draw_box(ax, 5.1, 1.75, 2.1, 0.72, "Multilingual\n(EN / KN / Kanglish)", bg="white", edge=GREEN_BORDER, fontsize=7.5)
    draw_box(ax, 7.4, 1.75, 2.1, 0.72, "Resolution & Trends\n(Groq / DBSCAN)", bg="white", edge=GREEN_BORDER, fontsize=7.5)

    draw_arrow(ax, 5, 1.60, 5, 1.20, "Parameterized SQL")

    # Tier 4: Data Persistence Layer
    t4 = patches.FancyBboxPatch((0.3, 0.2), 9.4, 0.95, boxstyle="round,pad=0.05,rounding_size=0.1", facecolor=AMBER_BG, edgecolor=AMBER_BORDER, lw=1.5)
    ax.add_patch(t4)
    ax.text(5, 0.96, "4. DATA PERSISTENCE LAYER (SQLite 3 RDBMS with 5 Multi-Column Covering Indexes)", ha="center", va="center", fontsize=9.5, fontweight="bold", color="#744210")
    draw_box(ax, 0.5, 0.3, 1.7, 0.5, "users\n(RBAC)", bg="white", edge=AMBER_BORDER, fontsize=7.5)
    draw_box(ax, 2.35, 0.3, 1.7, 0.5, "complaints\n(Master)", bg="white", edge=AMBER_BORDER, fontsize=7.5)
    draw_box(ax, 4.2, 0.3, 1.7, 0.5, "complaint_history\n(Audit Log)", bg="white", edge=AMBER_BORDER, fontsize=7.5)
    draw_box(ax, 6.05, 0.3, 1.7, 0.5, "duplicate_detects\n(Similarity)", bg="white", edge=AMBER_BORDER, fontsize=7.5)
    draw_box(ax, 7.9, 0.3, 1.6, 0.5, "embeddings\n(Vector Cache)", bg="white", edge=AMBER_BORDER, fontsize=7.5)

    plt.tight_layout()
    plt.savefig(OUT_DIR / "fig_4_1_architecture.png", bbox_inches="tight")
    plt.close()

# -------------------------------------------------------------
# 2. End-to-End Workflow Diagram (Figure 4.2)
# -------------------------------------------------------------
def create_workflow_diagram():
    fig, ax = plt.subplots(figsize=(9, 9.5), dpi=300)
    ax.set_xlim(0, 9)
    ax.set_ylim(0, 10)
    ax.axis("off")

    ax.text(4.5, 9.75, "Figure 4.2: End-to-End Civic Complaint Resolution Workflow", ha="center", va="center", fontsize=12, fontweight="bold", color=NAVY)

    steps = [
        (8.9, "1. Citizen Registration / Login", "Authenticate via /citizen/login or register new account", LIGHT_BLUE, BLUE),
        (7.9, "2. Compose Grievance & Attach Photo", "Input description (EN/KN), Bengaluru ward, GPS coords & photo", LIGHT_BLUE, BLUE),
        (6.8, "3. Real-Time Pre-Submission AI Analysis", "TF-IDF Category + Priority Triage + PIL/NumPy Photo Heuristics\n+ Semantic & Haversine Proximity Duplicate Check (800m)", GREEN_BG, GREEN_BORDER),
    ]
    for y, title, desc, bg, ed in steps:
        draw_box(ax, 1.5, y, 6.0, 0.72, f"{title}\n{desc}", bg=bg, edge=ed, fontsize=8)

    draw_arrow(ax, 4.5, 8.85, 4.5, 8.65)
    draw_arrow(ax, 4.5, 7.85, 4.5, 7.55)
    draw_arrow(ax, 4.5, 6.75, 4.5, 6.35)

    # Decision Diamond
    diamond = patches.Polygon([[4.5, 6.3], [6.0, 5.8], [4.5, 5.3], [3.0, 5.8]], facecolor=AMBER_BG, edgecolor=AMBER_BORDER, lw=1.5)
    ax.add_patch(diamond)
    ax.text(4.5, 5.8, "Duplicate Found\nNearby (<800m)?", ha="center", va="center", fontsize=8, fontweight="bold", color="#744210")

    # Left & Right Branches
    ax.plot([3.0, 1.8], [5.8, 5.8], color=NAVY, lw=1.3)
    draw_arrow(ax, 1.8, 5.8, 1.8, 5.15)
    ax.text(2.3, 5.95, "Yes", fontsize=8, fontweight="bold", color=NAVY)
    draw_box(ax, 0.5, 4.5, 2.7, 0.6, "Display Duplicate Alert\n(Link or Proceed)", bg="white", edge=AMBER_BORDER, fontsize=7.5)

    ax.plot([6.0, 7.2], [5.8, 5.8], color=NAVY, lw=1.3)
    draw_arrow(ax, 7.2, 5.8, 7.2, 5.15)
    ax.text(6.5, 5.95, "No", fontsize=8, fontweight="bold", color=NAVY)
    draw_box(ax, 5.8, 4.5, 2.7, 0.6, "Direct Submission\nProceed to Save", bg="white", edge=GREEN_BORDER, fontsize=7.5)

    # Merge back
    ax.plot([1.8, 1.8, 4.5], [4.45, 4.2, 4.2], color=NAVY, lw=1.3)
    ax.plot([7.2, 7.2, 4.5], [4.45, 4.2, 4.2], color=NAVY, lw=1.3)
    draw_arrow(ax, 4.5, 4.2, 4.5, 3.85)

    bottom_steps = [
        (3.1, "4. Persistence & Tracking Generation", "Save to SQLite; assign unique tracking ID: BLR-YYYYMMDD-XXXX", LIGHT_BLUE, BLUE),
        (2.15, "5. Automated Department Routing & SLA", "Dispatch to BBMP Roads, BBMP SWM, BWSSB, BESCOM, or BTP", LIGHT_BLUE, BLUE),
        (1.2, "6. Officer Review & AI Resolution SOP", "Inspect XAI token weights; invoke Groq / Offline SOP guidance", GREEN_BG, GREEN_BORDER),
        (0.25, "7. Lifecycle Resolution & Bilingual Update", "Status transitions logged; EN/KN summary delivered to citizen", AMBER_BG, AMBER_BORDER),
    ]
    for y, title, desc, bg, ed in bottom_steps:
        draw_box(ax, 1.5, y, 6.0, 0.70, f"{title}\n{desc}", bg=bg, edge=ed, fontsize=8)

    draw_arrow(ax, 4.5, 3.05, 4.5, 2.88)
    draw_arrow(ax, 4.5, 2.10, 4.5, 1.93)
    draw_arrow(ax, 4.5, 1.15, 4.5, 0.98)

    plt.tight_layout()
    plt.savefig(OUT_DIR / "fig_4_2_workflow.png", bbox_inches="tight")
    plt.close()

# -------------------------------------------------------------
# 3. Use Case Diagram (Figure 5.1)
# -------------------------------------------------------------
def create_use_case_diagram():
    fig, ax = plt.subplots(figsize=(10, 7.5), dpi=300)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 8)
    ax.axis("off")

    ax.text(5, 7.75, "Figure 5.1: Comprehensive System Use Case Diagram", ha="center", va="center", fontsize=12, fontweight="bold", color=NAVY)

    # System Boundary
    bound = patches.Rectangle((2.5, 0.4), 5.0, 7.0, facecolor="#F8FAFC", edgecolor=NAVY, lw=2.0, linestyle="-")
    ax.add_patch(bound)
    ax.text(5.0, 7.2, "CivicSense AI System Boundary", ha="center", va="center", fontsize=10, fontweight="bold", color=NAVY)

    use_cases = [
        (6.5, "UC1: Register & Authenticate"),
        (5.9, "UC2: Submit Complaint & Photo"),
        (5.3, "UC3: Review AI Duplicate Warning"),
        (4.7, "UC4: Track Complaint & Summary"),
        (4.0, "UC5: Filter Dept & Ward Queue"),
        (3.4, "UC6: Inspect XAI Token Weights"),
        (2.8, "UC7: Generate AI Resolution SOP"),
        (2.2, "UC8: Update Status & Notes"),
        (1.6, "UC9: Audit Duplicate Logs"),
        (1.0, "UC10: View DBSCAN Hotspots & Trends"),
    ]

    for y, label in use_cases:
        el = patches.Ellipse((5.0, y), 4.0, 0.45, facecolor=LIGHT_BLUE, edgecolor=BLUE, lw=1.2)
        ax.add_patch(el)
        ax.text(5.0, y, label, ha="center", va="center", fontsize=8.5, fontweight="bold", color=NAVY)

    # Left Actors
    draw_box(ax, 0.3, 5.2, 1.5, 0.8, "Citizen\nUser", bg=AMBER_BG, edge=AMBER_BORDER, fontsize=9)
    draw_box(ax, 0.3, 1.4, 1.5, 0.8, "Public\nVisitor", bg=LIGHT_GRAY, edge=SLATE, fontsize=9)

    for y in [6.5, 5.9, 5.3, 4.7]:
        ax.plot([1.8, 3.0], [5.6, y], color=SLATE, lw=1.0)
    ax.plot([1.8, 3.0], [1.8, 4.7], color=SLATE, lw=1.0, linestyle="--")

    # Right Actors
    draw_box(ax, 8.2, 3.2, 1.5, 0.8, "Municipal\nOfficer", bg=GREEN_BG, edge=GREEN_BORDER, fontsize=9)
    draw_box(ax, 8.2, 1.1, 1.5, 0.8, "Municipal\nAdmin", bg=LIGHT_BLUE, edge=NAVY, fontsize=9)

    for y in [6.5, 4.0, 3.4, 2.8, 2.2]:
        ax.plot([8.2, 7.0], [3.6, y], color=SLATE, lw=1.0)
    for y in [6.5, 1.6, 1.0]:
        ax.plot([8.2, 7.0], [1.5, y], color=SLATE, lw=1.0)

    plt.tight_layout()
    plt.savefig(OUT_DIR / "fig_5_1_use_case.png", bbox_inches="tight")
    plt.close()

# -------------------------------------------------------------
# 4. Class Diagram (Figure 5.2)
# -------------------------------------------------------------
def create_class_diagram():
    fig, ax = plt.subplots(figsize=(10.5, 7.5), dpi=300)
    ax.set_xlim(0, 10.5)
    ax.set_ylim(0, 8)
    ax.axis("off")

    ax.text(5.25, 7.75, "Figure 5.2: Object-Oriented Domain Service Class Diagram", ha="center", va="center", fontsize=12, fontweight="bold", color=NAVY)

    draw_box(ax, 0.3, 5.0, 3.1, 2.3, "DatabaseService",
             ["- db_path: Path", "- conn: Connection", "+ init_db(): void", "+ create_complaint(data): int",
              "+ get_complaint_by_id(): dict", "+ update_status(id, st): bool", "+ save_duplicate(): int"],
             bg=AMBER_BG, edge=AMBER_BORDER, fontsize=8)

    draw_box(ax, 3.8, 5.0, 3.1, 2.3, "BengaluruNLPClassifier",
             ["- models_dir: Path", "- primary_pipeline: Pipeline", "- UNCERTAINTY_THRESH = 0.30",
              "+ train_and_evaluate(): dict", "+ predict(text, thresh): dict", "+ get_metrics(): dict"],
             bg=LIGHT_BLUE, edge=BLUE, fontsize=8)

    draw_box(ax, 7.2, 5.0, 3.0, 2.3, "BengaluruPriorityService",
             ["- urgency_levels: list", "- hazard_lexicons: dict", "+ extract_features(text): dict",
              "+ predict_priority(text): dict", "+ generate_rationale(): str"],
             bg=LIGHT_BLUE, edge=BLUE, fontsize=8)

    draw_box(ax, 0.3, 2.1, 3.1, 2.3, "BengaluruDuplicateService",
             ["- sim_threshold = 0.70", "- max_geo_meters = 800.0", "+ encode_text(text): ndarray",
              "+ haversine_distance(): float", "+ evaluate_pair(): dict", "+ find_duplicates(): list"],
             bg=GREEN_BG, edge=GREEN_BORDER, fontsize=8)

    draw_box(ax, 3.8, 2.1, 3.1, 2.3, "ImageAnalysisService",
             ["- MAX_IMAGE_DIM = 1200", "- CATEGORY_MAPPING: dict", "+ extract_visual_features(): dict",
              "+ classify_heuristics(): dict", "+ analyze_image(src): dict"],
             bg=GREEN_BG, edge=GREEN_BORDER, fontsize=8)

    draw_box(ax, 7.2, 2.1, 3.0, 2.3, "ExplainableAIService",
             ["- DOMAIN_LEXICONS: dict", "- URGENCY_TRIGGERS: dict", "+ explain_complaint(): dict",
              "+ get_token_weights(): dict", "+ extract_hazard_markers()"],
             bg=GREEN_BG, edge=GREEN_BORDER, fontsize=8)

    draw_box(ax, 1.8, 0.25, 3.2, 1.4, "MultilingualService",
             ["+ detect_language(text): dict", "+ normalize_to_english(): str", "+ generate_citizen_summary()"],
             bg=LIGHT_GRAY, edge=SLATE, fontsize=8)

    draw_box(ax, 5.5, 0.25, 3.4, 1.4, "CivicResolutionAssistant",
             ["- groq_model: LLaMA-3.3-70B", "+ generate_sop(complaint): dict", "+ deterministic_fallback(): dict"],
             bg=LIGHT_GRAY, edge=SLATE, fontsize=8)

    # Arrows
    draw_arrow(ax, 1.85, 4.45, 1.85, 4.95, "Persists")
    draw_arrow(ax, 8.7, 4.45, 5.5, 4.95, "Explains")
    draw_arrow(ax, 3.4, 1.65, 3.8, 4.95, "Normalizes")

    plt.tight_layout()
    plt.savefig(OUT_DIR / "fig_5_2_class_diagram.png", bbox_inches="tight")
    plt.close()

# -------------------------------------------------------------
# 5. ER Diagram (Figure 5.3)
# -------------------------------------------------------------
def create_er_diagram():
    fig, ax = plt.subplots(figsize=(10.5, 7.5), dpi=300)
    ax.set_xlim(0, 10.5)
    ax.set_ylim(0, 8)
    ax.axis("off")

    ax.text(5.25, 7.75, "Figure 5.3: Relational Entity-Relationship (ER) Schema Diagram", ha="center", va="center", fontsize=12, fontweight="bold", color=NAVY)

    draw_box(ax, 0.4, 4.6, 2.7, 2.5, "USERS",
             ["PK  id (INTEGER)", "UQ  email (TEXT)", "    fullname (TEXT)", "    department (TEXT)",
              "    role (citizen/officer/admin)", "    password_hash (TEXT)", "    created_at (TIMESTAMP)"],
             bg=LIGHT_BLUE, edge=BLUE, fontsize=8)

    draw_box(ax, 4.0, 3.8, 3.0, 3.3, "COMPLAINTS",
             ["PK  id (INTEGER)", "UQ  tracking_number (TEXT)", "FK  citizen_id -> users(id)",
              "    title, description (TEXT)", "    category, priority (TEXT)", "    department, borough (TEXT)",
              "    latitude, longitude (REAL)", "    image_filename (TEXT)", "    status (TEXT)",
              "FK  assigned_officer_id", "    created_at, updated_at"],
             bg=AMBER_BG, edge=AMBER_BORDER, fontsize=8)

    draw_box(ax, 7.6, 4.6, 2.6, 2.4, "COMPLAINT_EMBEDDINGS",
             ["PK,FK complaint_id", "      embedding_json (TEXT)", "      model_name (TEXT)",
              "      created_at (TIMESTAMP)"],
             bg=LIGHT_GRAY, edge=SLATE, fontsize=8)

    draw_box(ax, 0.4, 0.6, 2.8, 2.4, "COMPLAINT_HISTORY",
             ["PK  id (INTEGER)", "FK  complaint_id", "    previous_status (TEXT)",
              "    new_status (TEXT)", "FK  updated_by -> users(id)", "    remarks (TEXT)", "    created_at (TIMESTAMP)"],
             bg=GREEN_BG, edge=GREEN_BORDER, fontsize=8)

    draw_box(ax, 4.0, 0.4, 3.2, 2.6, "DUPLICATE_DETECTIONS",
             ["PK  id (INTEGER)", "FK  complaint_id", "FK  matched_complaint_id",
              "    similarity_score (REAL)", "    geo_distance_meters (REAL)",
              "    location_match_level (TEXT)", "    review_status (TEXT)", "    admin_decision (TEXT)"],
             bg=GREEN_BG, edge=GREEN_BORDER, fontsize=8)

    draw_box(ax, 7.6, 0.8, 2.6, 2.0, "DATASETS & ANALYSIS",
             ["PK  id (INTEGER)", "FK  user_id -> users(id)", "    original_filename",
              "    row_count, col_count", "    summary_json (TEXT)"],
             bg=LIGHT_GRAY, edge=SLATE, fontsize=8)

    # Cardinality lines
    draw_arrow(ax, 3.15, 5.8, 3.95, 5.8, "1:N")
    draw_arrow(ax, 7.05, 5.8, 7.55, 5.8, "1:1")
    draw_arrow(ax, 4.5, 3.75, 2.5, 3.05, "1:N")
    draw_arrow(ax, 5.5, 3.75, 5.5, 3.05, "1:N")
    draw_arrow(ax, 1.8, 4.55, 1.8, 3.05, "1:N")

    plt.tight_layout()
    plt.savefig(OUT_DIR / "fig_5_3_er_diagram.png", bbox_inches="tight")
    plt.close()

if __name__ == "__main__":
    create_architecture_diagram()
    create_workflow_diagram()
    create_use_case_diagram()
    create_class_diagram()
    create_er_diagram()
    print("Successfully generated all 5 graphical diagrams in figures/")
