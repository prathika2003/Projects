"""
CivicSense AI - Academic Project Report Content Definition
Master of Computer Applications (MCA) Final Year Project Report
RNS Institute of Technology (RNSIT), Bengaluru - 2026-27
"""

TITLE = "CivicSense AI – Intelligent Public Complaint Analysis and Civic Issue Prediction System"
INSTITUTION = "RNS Institute of Technology (RNSIT), Bengaluru"
DEPARTMENT = "Department of Master of Computer Applications (MCA)"
ACADEMIC_YEAR = "2026–2027"

STUDENT_NAME = "[CANDIDATE NAME - e.g., Prathika R]"
USN = "[UNIVERSITY SEAT NUMBER - e.g., 1RN24MCXXX]"
GUIDE_NAME = "[INTERNAL GUIDE NAME, Designation, Department of MCA, RNSIT]"
HOD_NAME = "[HEAD OF DEPARTMENT NAME, Professor & HOD, Department of MCA, RNSIT]"
PRINCIPAL_NAME = "[PRINCIPAL NAME, RNS Institute of Technology, Bengaluru]"

ABSTRACT_TEXT = """Rapid urban expansion across metropolitan regions such as Bengaluru has dramatically escalated the frequency, volume, and heterogeneity of municipal complaints registered by citizens. Conventional municipal redressal mechanisms often suffer from severe operational bottlenecks, including unstructured textual reporting, multi-department ambiguity, delayed emergency triage, redundant duplicate submissions for localized civic breakdowns, and an acute lack of transparent citizen communication.

To resolve these pressing urban governance challenges, this project presents CivicSense AI—an intelligent, localized public complaint analysis and civic issue decision-support system. Developed for Bengaluru's civic topology and configured across primary municipal domains (Roads and Potholes, Garbage and Waste, Water Supply, Drainage and Sewage, Streetlights, and Traffic Infrastructure), CivicSense AI combines modern full-stack web engineering with machine learning and explainable artificial intelligence.

The system features: (1) an NLP categorization engine utilizing TF-IDF n-gram vectorization and balanced multinomial Logistic Regression alongside Random Forest benchmarks; (2) context-aware priority classification triaging citizen reports into Low, Medium, High, and Critical urgency; (3) a hybrid semantic duplicate complaint detection engine integrating dense text embeddings, category compatibility rules, and geographic proximity calculations via the spherical Haversine formula; (4) an automated department routing matrix directing complaints to configured municipal agencies (BBMP Infrastructure, BBMP SWM, BWSSB, BESCOM, and BTP); (5) heuristic computer vision image analysis powered by PIL and NumPy feature extraction (asphalt cavity depression, color dispersion, and edge gradient density); (6) Explainable AI (XAI) transparently attributing category and priority rationale to token weights and municipal hazard markers; (7) multilingual processing supporting English, native Kannada script, and Romanized Kanglish; (8) density-based geospatial clustering using Haversine DBSCAN for localized civic hotspot discovery; and (9) an AI resolution assistant leveraging Groq LLaMA-3.3-70B with robust deterministic domain fallbacks.

The architecture is implemented using Python 3.12, Flask 3.0.3, SQLite 3, Scikit-learn 1.5.0, NumPy, and Pandas, secured with role-based access control, sliding-window rate limiting, and CSRF protection. System integrity is verified through an automated test suite comprising 176 test cases achieving 100% pass rate. The resulting platform delivers an auditable, transparent, and computationally efficient framework for contemporary smart municipal administration."""

print("Loaded report content metadata successfully.")
