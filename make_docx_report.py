# -*- coding: utf-8 -*-
"""
CivicSense AI - Native OpenXML Word (.docx) Generator with Embedded Figures & Screenshots
Embeds all 5 graphical diagrams and 12 genuine live screenshots directly into word/media/.
"""

import os
import sys
import zipfile
from pathlib import Path
from PIL import Image

from report_content_part1 import (
    PROJECT_TITLE, INSTITUTION, DEPARTMENT, ACADEMIC_YEAR,
    CANDIDATE_NAME, USN, INTERNAL_GUIDE, HOD, PRINCIPAL,
    ABSTRACT, DECLARATION, ACKNOWLEDGEMENT
)
from report_data import CHAPTERS, REFERENCES

FIGURES_DIR = Path(r"C:\Users\prath\OneDrive\Desktop\project\CivicSense_AI\figures")

DIAGRAM_MAP = {
    "4.1": ("fig_4_1_architecture.png", "Figure 4.1: CivicSense AI 4-Tier System Architecture"),
    "4.2": ("fig_4_2_workflow.png", "Figure 4.2: End-to-End Civic Complaint Resolution Workflow"),
    "5.1": ("fig_5_1_use_case.png", "Figure 5.1: Comprehensive System Use Case Diagram"),
    "5.2": ("fig_5_2_class_diagram.png", "Figure 5.2: Object-Oriented Domain Service Class Diagram"),
    "5.3": ("fig_5_3_er_diagram.png", "Figure 5.3: Relational Entity-Relationship (ER) Schema Diagram"),
}

SCREENSHOTS = [
    ("fig_6_1_login.png", "Figure 6.1: Official Authentication View (/login)"),
    ("fig_6_2_citizen_register.png", "Figure 6.2: Citizen Registration Console (/citizen/register)"),
    ("fig_6_3_citizen_dashboard.png", "Figure 6.3: Citizen Operational Dashboard (/citizen/my-complaints)"),
    ("fig_6_4_submit_complaint.png", "Figure 6.4: Complaint Intake Form with GPS (/citizen/submit-complaint)"),
    ("fig_6_5_ai_analysis.png", "Figure 6.5: Real-Time AI Pre-Submission Insight & Duplicate Warning"),
    ("fig_6_6_image_analysis.png", "Figure 6.6: Photographic Image Upload & Feature Analysis Section"),
    ("fig_6_7_track.png", "Figure 6.7: Public Lifecycle Tracking Console (/track)"),
    ("fig_6_8_admin_dashboard.png", "Figure 6.8: Administrator Central Governance Console (/dashboard)"),
    ("fig_6_9_admin_complaints.png", "Figure 6.9: Officer Department Resolution Workbench (/admin/complaints)"),
    ("fig_6_10_xai_panel.png", "Figure 6.10: Explainable AI (XAI) Inspection & Resolution View"),
    ("fig_6_11_hotspots.png", "Figure 6.11: Geospatial DBSCAN Hotspot Density Map (/hotspots)"),
    ("fig_6_12_trends.png", "Figure 6.12: Predictive Grievance Velocity & Surge Forecasts (/trends)"),
]

def escape_xml(text: str) -> str:
    if not text:
        return ""
    return (text.replace("&", "&amp;")
                .replace("<", "&lt;")
                .replace(">", "&gt;")
                .replace('"', "&quot;")
                .replace("'", "&apos;"))

def build_content_types() -> str:
    return """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Default Extension="png" ContentType="image/png"/>
  <Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
  <Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>
  <Override PartName="/word/settings.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.settings+xml"/>
  <Override PartName="/word/header1.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.header+xml"/>
  <Override PartName="/word/footer1.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"/>
</Types>"""

def build_root_rels() -> str:
    return """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>
</Relationships>"""

def build_document_rels(image_rels: list) -> str:
    rels = [
        '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>',
        '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/settings" Target="settings.xml"/>',
        '<Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/header" Target="header1.xml"/>',
        '<Relationship Id="rId4" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer" Target="footer1.xml"/>',
    ]
    for r_id, fname in image_rels:
        rels.append(f'<Relationship Id="{r_id}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="media/{fname}"/>')
    return f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  {''.join(rels)}
</Relationships>"""

def build_settings() -> str:
    return """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:settings xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:zoom w:percent="100"/>
  <w:defaultTabStop w:val="720"/>
  <w:characterSpacingControl w:val="doNotCompress"/>
</w:settings>"""

def build_header() -> str:
    return """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:hdr xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:p>
    <w:pPr>
      <w:jc w:val="right"/>
      <w:pBdr><w:bottom w:val="single" w:sz="4" w:space="4" w:color="CBD5E0"/></w:pBdr>
    </w:pPr>
    <w:r>
      <w:rPr><w:rFonts w:ascii="Calibri" w:hAnsi="Calibri"/><w:sz w:val="18"/><w:color w:val="718096"/></w:rPr>
      <w:t>CivicSense AI – MCA Final Year Project Report (2026–27)</w:t>
    </w:r>
  </w:p>
</w:hdr>"""

def build_footer() -> str:
    return """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:ftr xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:p>
    <w:pPr>
      <w:tabs><w:tab w:val="right" w:pos="9360"/></w:tabs>
      <w:pBdr><w:top w:val="single" w:sz="4" w:space="4" w:color="CBD5E0"/></w:pBdr>
    </w:pPr>
    <w:r><w:rPr><w:rFonts w:ascii="Calibri" w:hAnsi="Calibri"/><w:sz w:val="18"/><w:color w:val="718096"/></w:rPr><w:t>Department of MCA, RNSIT Bengaluru</w:t></w:r>
    <w:r><w:tab/></w:r>
    <w:r><w:rPr><w:rFonts w:ascii="Calibri" w:hAnsi="Calibri"/><w:sz w:val="18"/><w:color w:val="718096"/></w:rPr><w:t>Page </w:t></w:r>
    <w:fldSimple w:instr="PAGE"/>
    <w:r><w:rPr><w:rFonts w:ascii="Calibri" w:hAnsi="Calibri"/><w:sz w:val="18"/><w:color w:val="718096"/></w:rPr><w:t> of </w:t></w:r>
    <w:fldSimple w:instr="NUMPAGES"/>
  </w:p>
</w:ftr>"""

def build_styles() -> str:
    return """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:docDefaults>
    <w:rPrDefault>
      <w:rPr>
        <w:rFonts w:ascii="Calibri" w:hAnsi="Calibri" w:cs="Calibri"/>
        <w:sz w:val="23"/><w:szCs w:val="23"/><w:lang w:val="en-US"/>
      </w:rPr>
    </w:rPrDefault>
    <w:pPrDefault>
      <w:pPr><w:spacing w:line="320" w:lineRule="auto" w:after="140"/></w:pPr>
    </w:pPrDefault>
  </w:docDefaults>
  <w:style w:type="paragraph" w:styleId="Normal" w:default="1">
    <w:name w:val="Normal"/>
    <w:rPr><w:color w:val="2D3748"/></w:rPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="Heading1">
    <w:name w:val="heading 1"/>
    <w:pPr><w:spacing w:before="360" w:after="160"/><w:jc w:val="left"/><w:outlineLvl w:val="0"/></w:pPr>
    <w:rPr><w:rFonts w:ascii="Calibri" w:hAnsi="Calibri"/><w:b/><w:sz w:val="34"/><w:color w:val="1A365D"/></w:rPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="Heading2">
    <w:name w:val="heading 2"/>
    <w:pPr><w:spacing w:before="240" w:after="100"/><w:outlineLvl w:val="1"/></w:pPr>
    <w:rPr><w:rFonts w:ascii="Calibri" w:hAnsi="Calibri"/><w:b/><w:sz w:val="28"/><w:color w:val="2B6CB0"/></w:rPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="Heading3">
    <w:name w:val="heading 3"/>
    <w:pPr><w:spacing w:before="160" w:after="60"/><w:outlineLvl w:val="2"/></w:pPr>
    <w:rPr><w:rFonts w:ascii="Calibri" w:hAnsi="Calibri"/><w:b/><w:sz w:val="24"/><w:color w:val="2D3748"/></w:rPr>
  </w:style>
</w:styles>"""

def build_image_drawing(r_id: str, doc_pr_id: int, img_path: Path, max_width_inches: float = 5.8) -> str:
    with Image.open(img_path) as im:
        px_w, px_h = im.size
    emu_per_inch = 914400
    cx = int(max_width_inches * emu_per_inch)
    cy = int(cx * (px_h / px_w))
    # Cap height if too tall for A4 page (max ~6.8 inches)
    max_cy = int(6.8 * emu_per_inch)
    if cy > max_cy:
        cy = max_cy
        cx = int(cy * (px_w / px_h))

    return f"""<w:p>
  <w:pPr><w:jc w:val="center"/><w:spacing w:before="120" w:after="60"/></w:pPr>
  <w:r>
    <w:drawing>
      <wp:inline distT="0" distB="0" distL="0" distR="0"
                 xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing">
        <wp:extent cx="{cx}" cy="{cy}"/>
        <wp:docPr id="{doc_pr_id}" name="Picture {doc_pr_id}"/>
        <wp:cNvGraphicFramePr>
          <a:graphicFrameLocks xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" noChangeAspect="1"/>
        </wp:cNvGraphicFramePr>
        <a:graphic xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">
          <a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture">
            <pic:pic xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture">
              <pic:nvPicPr>
                <pic:cNvPr id="{doc_pr_id}" name="Picture {doc_pr_id}"/>
                <pic:cNvPicPr/>
              </pic:nvPicPr>
              <pic:blipFill>
                <a:blip r:embed="{r_id}" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"/>
                <a:stretch><a:fillRect/></a:stretch>
              </pic:blipFill>
              <pic:spPr>
                <a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm>
                <a:prstGeom prst="rect"><a:avLst/></a:prstGeom>
              </pic:spPr>
            </pic:pic>
          </a:graphicData>
        </a:graphic>
      </wp:inline>
    </w:drawing>
  </w:r>
</w:p>"""

def build_document_xml():
    body = []
    image_rels = []  # list of (r_id, filename)
    img_counter = 1

    def add_img(fname: str, caption: str):
        nonlocal img_counter
        img_path = FIGURES_DIR / fname
        if not img_path.exists():
            p(f"[Missing Image: {fname}]", italic=True, color="E53E3E")
            return
        r_id = f"rIdImg{img_counter}"
        image_rels.append((r_id, fname))
        body.append(build_image_drawing(r_id, img_counter, img_path))
        img_counter += 1
        p(caption, align="center", bold=True, italic=True, size=20, color="4A5568")

    def p(text: str, style: str = "Normal", align: str = "left", bold: bool = False, italic: bool = False, size: int = None, color: str = None):
        t = escape_xml(text)
        align_xml = f'<w:jc w:val="{align}"/>' if align != "left" else ""
        style_xml = f'<w:pStyle w:val="{style}"/>' if style else ""
        rpr = []
        if bold: rpr.append("<w:b/>")
        if italic: rpr.append("<w:i/>")
        if size: rpr.append(f'<w:sz w:val="{size}"/>')
        if color: rpr.append(f'<w:color w:val="{color}"/>')
        rpr_xml = f"<w:rPr>{''.join(rpr)}</w:rPr>" if rpr else ""
        body.append(f"""<w:p><w:pPr>{style_xml}{align_xml}</w:pPr><w:r>{rpr_xml}<w:t xml:space="preserve">{t}</w:t></w:r></w:p>""")

    def page_break():
        body.append("""<w:p><w:r><w:br w:type="page"/></w:r></w:p>""")

    # 1. Title Page
    p(PROJECT_TITLE.upper(), style="Heading1", align="center", bold=True, size=36, color="1A365D")
    p("", size=24)
    p("A Project Report Submitted to", align="center", italic=True, size=24, color="4A5568")
    p("VISVESVARAYA TECHNOLOGICAL UNIVERSITY (VTU), BELAGAVI", align="center", bold=True, size=26, color="1A365D")
    p("in partial fulfillment of the requirements for the award of the degree of", align="center", italic=True, size=22, color="4A5568")
    p("MASTER OF COMPUTER APPLICATIONS", align="center", bold=True, size=30, color="2B6CB0")
    p("", size=28)
    p("Submitted by:", align="center", bold=True, size=24, color="2D3748")
    p(CANDIDATE_NAME, align="center", bold=True, size=28, color="1A365D")
    p(f"USN: {USN}", align="center", bold=True, size=24, color="4A5568")
    p("", size=28)
    p("Under the Guidance of:", align="center", bold=True, size=24, color="2D3748")
    p(INTERNAL_GUIDE, align="center", bold=True, size=26, color="1A365D")
    p("", size=36)
    p(DEPARTMENT.upper(), align="center", bold=True, size=26, color="1A365D")
    p(INSTITUTION.upper(), align="center", bold=True, size=28, color="1A365D")
    p(f"Academic Year: {ACADEMIC_YEAR}", align="center", bold=True, size=24, color="4A5568")
    page_break()

    # 2. Declaration
    p("DECLARATION", style="Heading1", align="center", bold=True, size=32, color="1A365D")
    p("")
    p(DECLARATION)
    p("")
    p("Date: 25-11-2026")
    p("Place: Bengaluru")
    p("")
    p("Signature of the Candidate: ___________________________")
    p(f"{CANDIDATE_NAME} ({USN})", bold=True)
    page_break()

    # 3. Acknowledgement
    p("ACKNOWLEDGEMENT", style="Heading1", align="center", bold=True, size=32, color="1A365D")
    p("")
    p(ACKNOWLEDGEMENT)
    p("")
    p(CANDIDATE_NAME, bold=True)
    page_break()

    # 4. Abstract
    p("ABSTRACT", style="Heading1", align="center", bold=True, size=32, color="1A365D")
    p("")
    for para in ABSTRACT.split("\n\n"):
        p(para)
    page_break()

    # 5. Table of Contents
    p("TABLE OF CONTENTS", style="Heading1", align="center", bold=True, size=32, color="1A365D")
    p("")
    p("Sl. No.    Chapter / Section Title                                             Page No.", bold=True, color="1A365D")
    p("---------------------------------------------------------------------------------------------------------", color="CBD5E0")
    p("           Declaration ........................................................................ i")
    p("           Acknowledgement .................................................................... ii")
    p("           Abstract ........................................................................... iii")
    p("           List of Figures & Tables ........................................................... v")
    p("1.         CHAPTER 1 – INTRODUCTION ........................................................... 7", bold=True, color="1A365D")
    p("   1.1     Aim of the Project ................................................................. 7")
    p("   1.2     Objectives of the Project .......................................................... 7")
    p("2.         CHAPTER 2 – LITERATURE SURVEY ...................................................... 9", bold=True, color="1A365D")
    p("   2.1     Existing System and Proposed System ................................................ 9")
    p("   2.2     Tools and Technology Used .......................................................... 10")
    p("   2.3     Hardware and Software Requirements ................................................. 11")
    p("3.         CHAPTER 3 – SOFTWARE REQUIREMENTS SPECIFICATION .................................... 12", bold=True, color="1A365D")
    p("   3.1     Users .............................................................................. 12")
    p("   3.2     Functional Requirements ............................................................ 12")
    p("   3.3     Non-Functional Requirements ........................................................ 13")
    p("4.         CHAPTER 4 – SYSTEM DESIGN AND ANALYSIS ............................................. 14", bold=True, color="1A365D")
    p("   4.1     System Architecture ................................................................ 14")
    p("   4.2     Flow Diagram ....................................................................... 16")
    p("5.         CHAPTER 5 – DETAILED DESIGN ........................................................ 17", bold=True, color="1A365D")
    p("   5.1     Use Case Diagram ................................................................... 17")
    p("   5.2     Class Diagram ...................................................................... 18")
    p("   5.3     ER Diagram ......................................................................... 19")
    p("6.         CHAPTER 6 – IMPLEMENTATION ......................................................... 21", bold=True, color="1A365D")
    p("   6.1     Modules ............................................................................ 21")
    p("   6.2     Algorithms ......................................................................... 22")
    p("   6.3     Screenshots ........................................................................ 24")
    p("7.         CHAPTER 7 – SOFTWARE TESTING ....................................................... 25", bold=True, color="1A365D")
    p("   7.1     Types of Testing Conducted ......................................................... 25")
    p("   7.2     Test Cases ......................................................................... 25")
    p("   7.3     Test Results and Analysis .......................................................... 27")
    p("8.         CHAPTER 8 – CONCLUSION ............................................................. 28", bold=True, color="1A365D")
    p("9.         CHAPTER 9 – FUTURE ENHANCEMENTS .................................................... 29", bold=True, color="1A365D")
    p("           REFERENCES ......................................................................... 30", bold=True, color="1A365D")
    page_break()

    # 6. List of Figures & Tables
    p("LIST OF FIGURES", style="Heading1", align="center", bold=True, size=32, color="1A365D")
    p("")
    for _, cap in list(DIAGRAM_MAP.values()) + SCREENSHOTS:
        p(cap)
    p("")
    p("LIST OF TABLES", style="Heading1", align="center", bold=True, size=32, color="1A365D")
    p("")
    p("Table 2.1: Comparative Analysis between Existing Systems and CivicSense AI")
    p("Table 7.1: Comprehensive System Test Execution Matrix (176 Tests)")
    page_break()

    # 7. Chapters
    for ch in CHAPTERS:
        p(ch["title"], style="Heading1", bold=True, size=32, color="1A365D")
        p("")
        for sec in ch["sections"]:
            p(f"{sec['num']} {sec['title']}", style="Heading2", bold=True, size=28, color="2B6CB0")
            p("")
            for para in sec["content"]:
                p(para)
            
            if "table" in sec:
                tbl = sec["table"]
                p(tbl["caption"], style="Heading3", bold=True, color="1A365D")
                body.append("""<w:tbl><w:tblPr><w:tblW w:w="9360" w:type="dxa"/><w:tblBorders><w:top w:val="single" w:sz="6" w:space="0" w:color="CBD5E0"/><w:left w:val="none"/><w:bottom w:val="single" w:sz="6" w:space="0" w:color="CBD5E0"/><w:right w:val="none"/><w:insideH w:val="single" w:sz="4" w:space="0" w:color="E2E8F0"/><w:insideV w:val="none"/></w:tblBorders></w:tblPr>""")
                body.append("<w:tr><w:trPr><w:tblHeader/></w:trPr>")
                for h_text in tbl["headers"]:
                    body.append(f'<w:tc><w:tcPr><w:shd w:val="clear" w:color="auto" w:fill="1A365D"/></w:tcPr><w:p><w:r><w:rPr><w:b/><w:color w:val="FFFFFF"/><w:sz w:val="20"/></w:rPr><w:t>{escape_xml(h_text)}</w:t></w:r></w:p></w:tc>')
                body.append("</w:tr>")
                for row_idx, r_data in enumerate(tbl["rows"]):
                    fill = "F7FAFC" if row_idx % 2 == 1 else "FFFFFF"
                    body.append("<w:tr>")
                    for cell in r_data:
                        body.append(f'<w:tc><w:tcPr><w:shd w:val="clear" w:color="auto" w:fill="{fill}"/></w:tcPr><w:p><w:r><w:rPr><w:sz w:val="19"/><w:color w:val="2D3748"/></w:rPr><w:t>{escape_xml(cell)}</w:t></w:r></w:p></w:tc>')
                    body.append("</w:tr>")
                body.append("</w:tbl>")
                p("")

            # Embed graphical diagram for Sections 4.1, 4.2, 5.1, 5.2, 5.3
            if sec["num"] in DIAGRAM_MAP:
                fname, cap = DIAGRAM_MAP[sec["num"]]
                add_img(fname, cap)

            # Embed all 12 genuine live screenshots in Section 6.3
            if sec["num"] == "6.3":
                for fname, cap in SCREENSHOTS:
                    add_img(fname, cap)

        page_break()

    # 8. References
    p("REFERENCES", style="Heading1", bold=True, size=32, color="1A365D")
    p("")
    for ref in REFERENCES:
        p(f"[{ref['id']}] {ref['citation']}")
        p("")

    body.append("""<w:sectPr>
  <w:headerReference w:type="default" r:id="rId3" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"/>
  <w:footerReference w:type="default" r:id="rId4" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"/>
  <w:pgSz w:w="11906" w:h="16838"/>
  <w:pgMar w:top="1440" w:right="1440" w:bottom="1440" w:left="1800" w:header="720" w:footer="720"/>
</w:sectPr>""")

    doc_xml = f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"
            xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">
  <w:body>
    {''.join(body)}
  </w:body>
</w:document>"""
    return doc_xml, image_rels

def generate_docx(output_path: Path):
    doc_xml, image_rels = build_document_xml()
    with zipfile.ZipFile(output_path, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", build_content_types())
        z.writestr("_rels/.rels", build_root_rels())
        z.writestr("word/_rels/document.xml.rels", build_document_rels(image_rels))
        z.writestr("word/settings.xml", build_settings())
        z.writestr("word/header1.xml", build_header())
        z.writestr("word/footer1.xml", build_footer())
        z.writestr("word/styles.xml", build_styles())
        z.writestr("word/document.xml", doc_xml)
        for _, fname in image_rels:
            img_bytes = (FIGURES_DIR / fname).read_bytes()
            z.writestr(f"word/media/{fname}", img_bytes)
    print(f"Generated Word (.docx) report with {len(image_rels)} embedded images at {output_path} ({os.path.getsize(output_path)} bytes)")

if __name__ == "__main__":
    out1 = Path(r"C:\Users\prath\OneDrive\Desktop\project\CivicSense_AI\CivicSense_AI_Final_Project_Report.docx")
    out2 = Path(r"C:\Users\prath\OneDrive\Desktop\project\CivicSense_AI_Final_Project_Report.docx")
    generate_docx(out1)
    generate_docx(out2)
