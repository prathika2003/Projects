"""
CivicSense AI - Full Academic Project Report Generator
Master of Computer Applications (MCA) Final Year Project Report
RNS Institute of Technology (RNSIT), Bengaluru - 2026-27

Generates:
1. CivicSense_AI_Final_Project_Report.docx (OpenXML format with styles, tables, headers, footers)
2. CivicSense_AI_Final_Project_Report.pdf (Standard PDF 1.4 format with text, tables, headers, footers)
3. CivicSense_AI_Final_Project_Report.md (Full GitHub-flavored Markdown format)
4. Final_Project_Report_Verification.md (Audit and verification report)
"""

import os
import sys
import json
import zlib
import zipfile
import datetime
from pathlib import Path

BASE_DIR = Path(r"C:\Users\prath\OneDrive\Desktop\project\CivicSense_AI")
PROJECT_DIR = Path(r"C:\Users\prath\OneDrive\Desktop\project")

print("Report generator initialized.")
