# -*- coding: utf-8 -*-
"""
CivicSense AI - Report Content Repository
Contains full academic text, structured sections, tables, pseudocode, and diagrams.
"""

PROJECT_TITLE = "CivicSense AI – Intelligent Public Complaint Analysis and Civic Issue Prediction System"
INSTITUTION = "RNS Institute of Technology (RNSIT), Bengaluru"
DEPARTMENT = "Department of Master of Computer Applications (MCA)"
ACADEMIC_YEAR = "2026–2027"

CANDIDATE_NAME = "[CANDIDATE NAME - e.g., Prathika R]"
USN = "[UNIVERSITY SEAT NUMBER - e.g., 1RN24MCXXX]"
INTERNAL_GUIDE = "[INTERNAL GUIDE NAME, Designation, Department of MCA, RNSIT]"
HOD = "[HEAD OF DEPARTMENT NAME, Professor & HOD, Department of MCA, RNSIT]"
PRINCIPAL = "[PRINCIPAL NAME, RNS Institute of Technology, Bengaluru]"

ABSTRACT = """Rapid urban expansion across metropolitan regions such as Bengaluru has dramatically escalated the frequency, volume, and heterogeneity of municipal complaints registered by citizens. Conventional municipal redressal mechanisms often suffer from severe operational bottlenecks, including unstructured textual reporting, multi-department ambiguity, delayed emergency triage, redundant duplicate submissions for localized civic breakdowns, and an acute lack of transparent citizen communication.

To resolve these pressing urban governance challenges, this project presents CivicSense AI—an intelligent, localized public complaint analysis and civic issue decision-support system. Developed for Bengaluru's civic topology and configured across primary municipal domains (Roads and Potholes, Garbage and Waste, Water Supply, Drainage and Sewage, Streetlights, and Traffic Infrastructure), CivicSense AI combines modern full-stack web engineering with machine learning and explainable artificial intelligence.

The system features: (1) an NLP categorization engine utilizing TF-IDF n-gram vectorization and balanced multinomial Logistic Regression alongside Random Forest benchmarks; (2) context-aware priority classification triaging citizen reports into Low, Medium, High, and Critical urgency; (3) a hybrid semantic duplicate complaint detection engine integrating dense text embeddings, category compatibility rules, and geographic proximity calculations via the spherical Haversine formula; (4) an automated department routing matrix directing complaints to configured municipal agencies (BBMP Infrastructure, BBMP SWM, BWSSB, BESCOM, and BTP); (5) heuristic computer vision image analysis powered by PIL and NumPy feature extraction (asphalt cavity depression, color dispersion, and edge gradient density); (6) Explainable AI (XAI) transparently attributing category and priority rationale to token weights and municipal hazard markers; (7) multilingual processing supporting English, native Kannada script, and Romanized Kanglish; (8) density-based geospatial clustering using Haversine DBSCAN for localized civic hotspot discovery; and (9) an AI resolution assistant leveraging Groq LLaMA-3.3-70B with robust deterministic domain fallbacks.

The architecture is implemented using Python 3.12, Flask 3.0.3, SQLite 3, Scikit-learn 1.5.0, NumPy, and Pandas, secured with role-based access control, sliding-window rate limiting, and CSRF protection. System integrity is verified through an automated test suite comprising 176 test cases achieving 100% pass rate. The resulting platform delivers an auditable, transparent, and computationally efficient framework for contemporary smart municipal administration."""

DECLARATION = """I, [CANDIDATE NAME - e.g., Prathika R] (USN: [1RN24MCXXX]), bonafide student of Master of Computer Applications (MCA) at RNS Institute of Technology, Bengaluru, hereby declare that the project entitled "CivicSense AI – Intelligent Public Complaint Analysis and Civic Issue Prediction System" submitted to Visvesvaraya Technological University (VTU), Belagavi, in partial fulfillment of the requirements for the award of the Degree of Master of Computer Applications, is a record of original work carried out by me during the academic year 2026–2027.

The matter embodied in this report has not been submitted to any other University or Institution for the award of any degree or diploma. All source code, algorithmic formulations, and experimental evaluations presented herein reflect the actual implementation of the project."""

ACKNOWLEDGEMENT = """I express my profound gratitude and sincere thanks to our respected Principal, [PRINCIPAL NAME], RNS Institute of Technology, Bengaluru, for providing an excellent academic atmosphere and the requisite infrastructural facilities.

I place on record my heartfelt gratitude to Dr. [HEAD OF DEPARTMENT NAME], Professor and Head of the Department of Master of Computer Applications, for continuous encouragement, scholarly leadership, and support throughout the curriculum.

I express my deepest sense of gratitude and indebtedness to my project guide, [INTERNAL GUIDE NAME], Department of Master of Computer Applications, RNSIT, for invaluable guidance, constructive suggestions, and keen interest during the entire tenure of this project work.

I would also like to thank all faculty and non-teaching staff members of the Department of MCA, RNSIT, for their constant support and cooperation. Finally, I extend my affectionate gratitude to my parents and peers whose encouragement made this accomplishment possible."""

print("Loaded initial content.")
