# -*- coding: utf-8 -*-
"""
CivicSense AI - Master of Computer Applications Final Year Project Report Generator
Department of Master of Computer Applications, RNSIT, Bengaluru (2026-27)

Generates:
1. CivicSense_AI_Final_Project_Report.docx (Native OpenXML document)
2. CivicSense_AI_Final_Project_Report.pdf (Standard PDF 1.4 document)
3. CivicSense_AI_Final_Project_Report.md (GitHub Flavored Markdown document)
4. Final_Project_Report_Verification.md (Verification and placeholder audit)
"""

import os
import sys
import zlib
import zipfile
import re
from pathlib import Path

# Paths
OUTPUT_DIR = Path(r"C:\Users\prath\OneDrive\Desktop\project\CivicSense_AI")
ROOT_DIR = Path(r"C:\Users\prath\OneDrive\Desktop\project")

print("Initializing CivicSense AI Report Generation Engine...")
