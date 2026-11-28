# -*- coding: utf-8 -*-
"""
CivicSense AI - Markdown Report Generator
Generates CivicSense_AI_Final_Project_Report.md
"""

from pathlib import Path
from report_content_part1 import (
    PROJECT_TITLE, INSTITUTION, DEPARTMENT, ACADEMIC_YEAR,
    CANDIDATE_NAME, USN, INTERNAL_GUIDE, HOD, PRINCIPAL,
    ABSTRACT, DECLARATION, ACKNOWLEDGEMENT
)
from report_data import CHAPTERS, REFERENCES

def generate_markdown(output_path: Path):
    lines = []
    
    # Title Page
    lines.append(f"# {PROJECT_TITLE}")
    lines.append("")
    lines.append(f"**A Project Report Submitted to Visvesvaraya Technological University (VTU), Belagavi**  ")
    lines.append(f"*in partial fulfillment of the requirements for the award of the degree of*  ")
    lines.append(f"**MASTER OF COMPUTER APPLICATIONS**  ")
    lines.append("")
    lines.append(f"**Submitted by:**  ")
    lines.append(f"**Name:** {CANDIDATE_NAME}  ")
    lines.append(f"**USN:** {USN}  ")
    lines.append("")
    lines.append(f"**Under the Guidance of:**  ")
    lines.append(f"**Internal Guide:** {INTERNAL_GUIDE}  ")
    lines.append("")
    lines.append(f"**{DEPARTMENT}**  ")
    lines.append(f"**{INSTITUTION}**  ")
    lines.append(f"**Academic Year:** {ACADEMIC_YEAR}  ")
    lines.append("")
    lines.append("---")
    lines.append("")
    
    # Declaration
    lines.append("## DECLARATION")
    lines.append("")
    lines.append(DECLARATION)
    lines.append("")
    lines.append(f"**Date:** 25-11-2026  ")
    lines.append(f"**Place:** Bengaluru  ")
    lines.append("")
    lines.append(f"**Signature of the Candidate:** _______________________  ")
    lines.append(f"**{CANDIDATE_NAME}** ({USN})  ")
    lines.append("")
    lines.append("---")
    lines.append("")
    
    # Acknowledgement
    lines.append("## ACKNOWLEDGEMENT")
    lines.append("")
    lines.append(ACKNOWLEDGEMENT)
    lines.append("")
    lines.append(f"**{CANDIDATE_NAME}**  ")
    lines.append("")
    lines.append("---")
    lines.append("")
    
    # Abstract
    lines.append("## ABSTRACT")
    lines.append("")
    lines.append(ABSTRACT)
    lines.append("")
    lines.append("---")
    lines.append("")
    
    # Table of Contents
    lines.append("## TABLE OF CONTENTS")
    lines.append("")
    lines.append("| Sl. No. | Chapter / Section Title | Page No. |")
    lines.append("|:---:|:---|:---:|")
    lines.append("| | **Preliminary Pages** | |")
    lines.append("| | Declaration | i |")
    lines.append("| | Acknowledgement | ii |")
    lines.append("| | Abstract | iii |")
    lines.append("| | List of Figures | v |")
    lines.append("| | List of Tables | vi |")
    
    toc_entries = [
        ("1", "CHAPTER 1 – INTRODUCTION", "7"),
        ("1.1", "Aim of the Project", "7"),
        ("1.2", "Objectives of the Project", "7"),
        ("2", "CHAPTER 2 – LITERATURE SURVEY", "9"),
        ("2.1", "Existing System and Proposed System", "9"),
        ("2.2", "Tools and Technology Used", "10"),
        ("2.3", "Hardware and Software Requirements", "11"),
        ("3", "CHAPTER 3 – SOFTWARE REQUIREMENTS SPECIFICATION", "12"),
        ("3.1", "Users", "12"),
        ("3.2", "Functional Requirements", "12"),
        ("3.3", "Non-Functional Requirements", "13"),
        ("4", "CHAPTER 4 – SYSTEM DESIGN AND ANALYSIS", "14"),
        ("4.1", "System Architecture", "14"),
        ("4.2", "Flow Diagram", "16"),
        ("5", "CHAPTER 5 – DETAILED DESIGN", "17"),
        ("5.1", "Use Case Diagram", "17"),
        ("5.2", "Class Diagram", "18"),
        ("5.3", "ER Diagram", "19"),
        ("6", "CHAPTER 6 – IMPLEMENTATION", "21"),
        ("6.1", "Modules", "21"),
        ("6.2", "Algorithms", "22"),
        ("6.3", "Screenshots", "24"),
        ("7", "CHAPTER 7 – SOFTWARE TESTING", "25"),
        ("7.1", "Types of Testing Conducted", "25"),
        ("7.2", "Test Cases", "25"),
        ("7.3", "Test Results and Analysis", "27"),
        ("8", "CHAPTER 8 – CONCLUSION", "28"),
        ("9", "CHAPTER 9 – FUTURE ENHANCEMENTS", "29"),
        ("-", "REFERENCES", "30")
    ]
    for num, title, pg in toc_entries:
        if num in ["1", "2", "3", "4", "5", "6", "7", "8", "9", "-"]:
            lines.append(f"| **{num}** | **{title}** | **{pg}** |")
        else:
            lines.append(f"| {num} | {title} | {pg} |")
    lines.append("")
    lines.append("---")
    lines.append("")
    
    # List of Figures
    lines.append("## LIST OF FIGURES")
    lines.append("")
    lines.append("| Figure No. | Figure Caption | Page No. |")
    lines.append("|:---:|:---|:---:|")
    lines.append("| Figure 4.1 | CivicSense AI 4-Tier System Architecture | 8 |")
    lines.append("| Figure 4.2 | End-to-End Civic Complaint Resolution Workflow | 10 |")
    lines.append("| Figure 5.1 | Comprehensive System Use Case Diagram | 12 |")
    lines.append("| Figure 5.2 | Object-Oriented Domain Service Class Diagram | 14 |")
    lines.append("| Figure 5.3 | Relational Entity-Relationship (ER) Schema Diagram | 16 |")
    lines.append("| Figure 6.1 | Official Authentication View (/login) | 24 |")
    lines.append("| Figure 6.2 | Citizen Registration Console (/citizen/register) | 25 |")
    lines.append("| Figure 6.3 | Citizen Operational Dashboard (/citizen/dashboard) | 26 |")
    lines.append("| Figure 6.4 | Complaint Intake Form with GPS (/citizen/submit-complaint) | 27 |")
    lines.append("| Figure 6.5 | Real-Time AI Pre-Submission Duplicate Warning Card | 28 |")
    lines.append("| Figure 6.6 | Heuristic Photographic Feature Analysis Preview | 29 |")
    lines.append("| Figure 6.7 | Public Lifecycle Tracking Console (/track) | 30 |")
    lines.append("| Figure 6.8 | Administrator Central Governance Console (/dashboard) | 31 |")
    lines.append("| Figure 6.9 | Officer Department Resolution Workbench (/admin/complaints) | 32 |")
    lines.append("| Figure 6.10 | Explainable AI (XAI) Token Attribution Panel | 33 |")
    lines.append("| Figure 6.11 | Geospatial DBSCAN Hotspot Density Map (/hotspots) | 34 |")
    lines.append("| Figure 6.12 | Predictive Grievance Velocity & Surge Forecasts (/trends) | 35 |")
    lines.append("")
    lines.append("---")
    lines.append("")
    
    # List of Tables
    lines.append("## LIST OF TABLES")
    lines.append("")
    lines.append("| Table No. | Table Caption | Page No. |")
    lines.append("|:---:|:---|:---:|")
    lines.append("| Table 2.1 | Comparative Analysis between Existing Systems and CivicSense AI | 4 |")
    lines.append("| Table 7.1 | Comprehensive System Test Execution Matrix (176 Tests) | 38 |")
    lines.append("")
    lines.append("---")
    lines.append("")
    
    # Chapters Content
    for ch in CHAPTERS:
        lines.append(f"# {ch['title']}")
        lines.append("")
        for sec in ch["sections"]:
            lines.append(f"## {sec['num']} {sec['title']}")
            lines.append("")
            for p in sec["content"]:
                lines.append(p)
                lines.append("")
            
            if "table" in sec:
                tbl = sec["table"]
                lines.append(f"### {tbl['caption']}")
                lines.append("")
                lines.append("| " + " | ".join(tbl["headers"]) + " |")
                lines.append("|" + "|".join([":---" for _ in tbl["headers"]]) + "|")
                for row in tbl["rows"]:
                    lines.append("| " + " | ".join(row) + " |")
                lines.append("")
            
            if "diagram" in sec:
                lines.append("```text")
                lines.append(sec["diagram"])
                lines.append("```")
                lines.append("")
        
        lines.append("---")
        lines.append("")
        
    # References
    lines.append("# REFERENCES")
    lines.append("")
    for ref in REFERENCES:
        lines.append(f"[{ref['id']}] {ref['citation']}")
        lines.append("")
        
    content = "\n".join(lines)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Written Markdown report to {output_path} ({len(content)} chars)")

if __name__ == "__main__":
    out1 = Path(r"C:\Users\prath\OneDrive\Desktop\project\CivicSense_AI\CivicSense_AI_Final_Project_Report.md")
    out2 = Path(r"C:\Users\prath\OneDrive\Desktop\project\CivicSense_AI_Final_Project_Report.md")
    generate_markdown(out1)
    generate_markdown(out2)
