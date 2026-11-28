# -*- coding: utf-8 -*-
"""
CivicSense AI - Academic Report Generator Script
Builds the complete MCA Project Report across all deliverables:
- Markdown (.md)
- Microsoft Word (.docx) via pure OpenXML
- Adobe PDF (.pdf) via pure PDF 1.4 streaming
- Verification report (.md)
"""

import os
import sys
import zlib
import zipfile
import re
from pathlib import Path

# Paths
BASE_DIR = Path(r"C:\Users\prath\OneDrive\Desktop\project\CivicSense_AI")
PROJECT_DIR = Path(r"C:\Users\prath\OneDrive\Desktop\project")

print("Building report structures...")
