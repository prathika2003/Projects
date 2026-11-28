# -*- coding: utf-8 -*-
"""
CivicSense AI - Native Pure-Python PDF 1.4 Generator with Embedded Images
Embeds all 5 graphical diagrams and 12 genuine live screenshots as PDF Image XObjects
and performs automatic two-pass TOC page number synchronization.
"""

import os
import sys
import zlib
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

def escape_pdf_str(s: str) -> str:
    if not s:
        return ""
    clean = (s.replace("–", "-").replace("—", "-").replace("’", "'")
              .replace("“", '"').replace("”", '"').replace("…", "...")
              .replace("≤", "<=").replace("≥", ">=").replace("≠", "!=")
              .replace("±", "+/-").replace("°", " deg").replace("•", "*")
              .replace("→", "->").replace("←", "<-").replace("√", "sqrt")
              .replace("²", "^2").replace("λ", "lambda").replace("ϕ", "phi")
              .replace("θ", "theta").replace("π", "pi").replace("Δ", "delta")
              .replace("σ", "sigma").replace("τ", "tau").replace("∇", "grad")
              .replace("mathbb{R}", "R").replace("mathbf", "").replace("text", "")
              .replace("argmax", "arg max"))
    res = []
    for ch in clean:
        if ch == "\\": res.append("\\\\")
        elif ch == "(": res.append("\\(")
        elif ch == ")": res.append("\\)")
        elif ord(ch) < 128: res.append(ch)
        else: res.append(f"\\{ord(ch):03o}")
    return "".join(res)

class PDFBuilder:
    def __init__(self):
        self.page_width = 595.28
        self.page_height = 841.89
        self.margin_left = 54.0
        self.margin_right = 54.0
        self.margin_top = 54.0
        self.margin_bottom = 54.0
        self.printable_width = self.page_width - self.margin_left - self.margin_right
        
        self.pages_content = []
        self.current_stream = []
        self.current_y = self.page_height - self.margin_top - 20
        self.current_page_idx = 1
        self.images = {}  # im_name -> (width, height, compressed_rgb_bytes)
        self.tracked_pages = {}  # heading_key -> page_num

    def new_page(self):
        if self.current_stream:
            self.pages_content.append(b"".join(self.current_stream))
            self.current_stream = []
        self.current_page_idx += 1
        self.current_y = self.page_height - self.margin_top - 20

    def draw_line(self, x1, y1, x2, y2, r=0.8, g=0.85, b=0.9, width=0.5):
        self.current_stream.append(f"{r:.3f} {g:.3f} {b:.3f} RG {width:.2f} w {x1:.2f} {y1:.2f} m {x2:.2f} {y2:.2f} l S\n".encode("latin1"))

    def draw_rect(self, x, y, w, h, fill_r=0.97, fill_g=0.98, fill_b=0.99, stroke_r=0.8, stroke_g=0.85, stroke_b=0.9):
        self.current_stream.append(
            f"{stroke_r:.3f} {stroke_g:.3f} {stroke_b:.3f} RG {fill_r:.3f} {fill_g:.3f} {fill_b:.3f} rg 0.5 w "
            f"{x:.2f} {y:.2f} {w:.2f} {h:.2f} re B\n".encode("latin1")
        )

    def draw_text(self, text, x, y, font="F1", size=10, r=0.18, g=0.22, b=0.28):
        escaped = escape_pdf_str(text)
        self.current_stream.append(
            f"BT /{font} {size} Tf {r:.3f} {g:.3f} {b:.3f} rg {x:.2f} {y:.2f} Td ({escaped}) Tj ET\n".encode("latin1")
        )

    def add_header_footer(self, page_num, total_pages):
        if page_num == 1:
            return
        self.draw_line(self.margin_left, 800, self.page_width - self.margin_right, 800, 0.8, 0.85, 0.9, 0.5)
        self.draw_text("CivicSense AI - MCA Final Year Project Report (2026-27)", self.margin_left, 806, font="F3", size=8.5, r=0.45, g=0.52, b=0.60)
        self.draw_line(self.margin_left, 45, self.page_width - self.margin_right, 45, 0.8, 0.85, 0.9, 0.5)
        self.draw_text("Department of MCA, RNSIT Bengaluru", self.margin_left, 32, font="F3", size=8.5, r=0.45, g=0.52, b=0.60)
        self.draw_text(f"Page {page_num} of {total_pages}", self.page_width - self.margin_right - 65, 32, font="F3", size=8.5, r=0.45, g=0.52, b=0.60)

    def wrap_text(self, text, max_chars):
        words = text.split(" ")
        lines, cur, cur_len = [], [], 0
        for w in words:
            if cur_len + len(w) + 1 <= max_chars:
                cur.append(w)
                cur_len += len(w) + 1
            else:
                if cur: lines.append(" ".join(cur))
                cur, cur_len = [w], len(w)
        if cur: lines.append(" ".join(cur))
        return lines

    def add_paragraph(self, text, font="F2", size=9.5, leading=13.5, r=0.18, g=0.22, b=0.28, space_after=8.0, align="left"):
        max_chars = int(self.printable_width / (size * 0.52))
        lines = self.wrap_text(text, max_chars)
        for line in lines:
            if self.current_y - leading < self.margin_bottom + 10:
                self.new_page()
            line_w = len(line) * (size * 0.50)
            x = self.margin_left + max(0.0, (self.printable_width - line_w) / 2.0) if align == "center" else self.margin_left
            self.draw_text(line, x, self.current_y, font=font, size=size, r=r, g=g, b=b)
            self.current_y -= leading
        self.current_y -= space_after

    def add_heading(self, text, level=1, track_key=None):
        if level == 1: size, leading, font, r, g, b, sb, sa = 16, 20, "F1", 0.10, 0.21, 0.36, 18, 10
        elif level == 2: size, leading, font, r, g, b, sb, sa = 12.5, 16, "F1", 0.17, 0.42, 0.69, 14, 6
        else: size, leading, font, r, g, b, sb, sa = 10.5, 14, "F1", 0.18, 0.22, 0.28, 10, 4

        if self.current_y - (size + sb + 30) < self.margin_bottom:
            self.new_page()
        else:
            self.current_y -= sb

        if track_key:
            self.tracked_pages[track_key] = self.current_page_idx

        max_chars = int(self.printable_width / (size * 0.55))
        lines = self.wrap_text(text, max_chars)
        for line in lines:
            if self.current_y - leading < self.margin_bottom + 10:
                self.new_page()
            self.draw_text(line, self.margin_left, self.current_y, font=font, size=size, r=r, g=g, b=b)
            self.current_y -= leading
        self.current_y -= sa

    def add_image(self, fname, caption, load_pixels=True):
        img_path = FIGURES_DIR / fname
        if not img_path.exists():
            self.add_paragraph(f"[Missing Image: {fname}]", font="F3", r=0.8, g=0.2, b=0.2)
            return

        with Image.open(img_path) as im:
            orig_w, orig_h = im.size
            if load_pixels:
                # Resize if wider than 1400px to keep PDF fast & compact
                if orig_w > 1400:
                    new_h = int(1400 * orig_h / orig_w)
                    im_resized = im.convert("RGB").resize((1400, new_h), Image.Resampling.LANCZOS)
                else:
                    im_resized = im.convert("RGB")
                rw, rh = im_resized.size
                comp = zlib.compress(im_resized.tobytes())
            else:
                rw, rh, comp = orig_w, orig_h, b""

        # Fit onto printable width (440 pt) or max height (310 pt)
        disp_w = 430.0
        disp_h = disp_w * (orig_h / orig_w)
        if disp_h > 310.0:
            disp_h = 310.0
            disp_w = disp_h * (orig_w / orig_h)

        needed_h = disp_h + 36.0
        if self.current_y - needed_h < self.margin_bottom + 10:
            self.new_page()

        im_name = f"Im{len(self.images) + 1}"
        self.images[im_name] = (rw, rh, comp)

        x_pos = self.margin_left + (self.printable_width - disp_w) / 2.0
        y_pos = self.current_y - disp_h
        # Draw subtle frame
        self.draw_rect(x_pos - 2, y_pos - 2, disp_w + 4, disp_h + 4, 1.0, 1.0, 1.0, 0.85, 0.88, 0.92)
        self.current_stream.append(f"q {disp_w:.2f} 0 0 {disp_h:.2f} {x_pos:.2f} {y_pos:.2f} cm /{im_name} Do Q\n".encode("latin1"))
        self.current_y = y_pos - 14.0
        self.add_paragraph(caption, font="F1", size=8.5, r=0.29, g=0.33, b=0.40, space_after=14.0, align="center")

    def add_table(self, headers, rows, caption=""):
        if caption:
            self.add_heading(caption, level=3)
        col_count = len(headers)
        col_w = self.printable_width / col_count
        row_h, header_h = 16.0, 18.0
        needed_h = header_h + min(5, len(rows)) * row_h + 20
        if self.current_y - needed_h < self.margin_bottom + 20:
            self.new_page()

        header_y = self.current_y - header_h
        self.draw_rect(self.margin_left, header_y, self.printable_width, header_h, 0.10, 0.21, 0.36, 0.10, 0.21, 0.36)
        for idx, h_text in enumerate(headers):
            self.draw_text(h_text[:28], self.margin_left + idx * col_w + 4, header_y + 4.5, font="F1", size=8.5, r=1.0, g=1.0, b=1.0)
        self.current_y = header_y

        for r_idx, r_data in enumerate(rows):
            if self.current_y - row_h < self.margin_bottom + 10:
                self.new_page()
                header_y = self.current_y - header_h
                self.draw_rect(self.margin_left, header_y, self.printable_width, header_h, 0.10, 0.21, 0.36, 0.10, 0.21, 0.36)
                for idx, h_text in enumerate(headers):
                    self.draw_text(h_text[:28], self.margin_left + idx * col_w + 4, header_y + 4.5, font="F1", size=8.5, r=1.0, g=1.0, b=1.0)
                self.current_y = header_y

            y_pos = self.current_y - row_h
            bg_r, bg_g, bg_b = (0.97, 0.98, 0.99) if r_idx % 2 == 1 else (1.0, 1.0, 1.0)
            self.draw_rect(self.margin_left, y_pos, self.printable_width, row_h, bg_r, bg_g, bg_b, 0.88, 0.91, 0.94)
            for idx, c_text in enumerate(r_data):
                self.draw_text(str(c_text)[:32], self.margin_left + idx * col_w + 4, y_pos + 4.0, font="F2", size=8.0, r=0.18, g=0.22, b=0.28)
            self.current_y = y_pos
        self.current_y -= 12.0

def build_pdf_binary(builder: PDFBuilder) -> bytes:
    if builder.current_stream:
        builder.pages_content.append(b"".join(builder.current_stream))
        builder.current_stream = []

    total_pages = len(builder.pages_content)
    final_pages = []
    for idx, page_bytes in enumerate(builder.pages_content):
        hf = PDFBuilder()
        hf.add_header_footer(idx + 1, total_pages)
        final_pages.append(b"".join(hf.current_stream) + page_bytes)

    pdf = [b"%PDF-1.4\n"]
    offsets = []

    def add_obj(content):
        offsets.append(sum(len(x) for x in pdf))
        idx = len(offsets)
        pdf.append(f"{idx} 0 obj\n".encode("latin1") + content + b"\nendobj\n")
        return idx

    # IDs: 1 Catalog, 2 Pages, 3..6 Fonts, 7..(7+N-1) Image XObjects, then Pages & Contents
    im_names = list(builder.images.keys())
    num_imgs = len(im_names)
    img_obj_ids = {name: 7 + i for i, name in enumerate(im_names)}
    base_pg_id = 7 + num_imgs
    page_obj_ids = [base_pg_id + 2 * i for i in range(total_pages)]
    content_obj_ids = [base_pg_id + 2 * i + 1 for i in range(total_pages)]

    add_obj(b"<< /Type /Catalog /Pages 2 0 R >>")
    kids_str = " ".join([f"{pid} 0 R" for pid in page_obj_ids])
    add_obj(f"<< /Type /Pages /Kids [{kids_str}] /Count {total_pages} >>".encode("latin1"))

    add_obj(b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>")
    add_obj(b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>")
    add_obj(b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Oblique /Encoding /WinAnsiEncoding >>")
    add_obj(b"<< /Type /Font /Subtype /Type1 /BaseFont /Courier /Encoding /WinAnsiEncoding >>")

    for name in im_names:
        rw, rh, comp = builder.images[name]
        add_obj(
            f"<< /Type /XObject /Subtype /Image /Width {rw} /Height {rh} "
            f"/ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /FlateDecode /Length {len(comp)} >>\nstream\n".encode("latin1") +
            comp + b"\nendstream"
        )

    xobj_entries = " ".join([f"/{name} {img_obj_ids[name]} 0 R" for name in im_names])
    resources_str = f"<< /Font << /F1 3 0 R /F2 4 0 R /F3 5 0 R /F4 6 0 R >> /XObject << {xobj_entries} >> >>"

    for idx, p_bytes in enumerate(final_pages):
        c_id = content_obj_ids[idx]
        add_obj(f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {builder.page_width:.2f} {builder.page_height:.2f}] /Resources {resources_str} /Contents {c_id} 0 R >>".encode("latin1"))
        comp = zlib.compress(p_bytes)
        add_obj(f"<< /Length {len(comp)} /Filter /FlateDecode >>\nstream\n".encode("latin1") + comp + b"\nendstream")

    xref_pos = sum(len(x) for x in pdf)
    pdf.append(f"xref\n0 {len(offsets) + 1}\n0000000000 65535 f \n".encode("latin1"))
    for off in offsets:
        pdf.append(f"{off:010d} 00000 n \n".encode("latin1"))
    pdf.append(f"trailer\n<< /Size {len(offsets) + 1} /Root 1 0 R >>\nstartxref\n{xref_pos}\n%%EOF\n".encode("latin1"))
    return b"".join(pdf)

def populate_builder(toc_pages=None, load_pixels=True) -> PDFBuilder:
    builder = PDFBuilder()
    tp = toc_pages or {}

    # Cover Page
    builder.current_y = 750
    builder.add_heading(PROJECT_TITLE.upper(), level=1)
    builder.current_y -= 15
    builder.add_paragraph("A Project Report Submitted to", font="F3", size=11, align="center")
    builder.add_heading("VISVESVARAYA TECHNOLOGICAL UNIVERSITY (VTU), BELAGAVI", level=2)
    builder.add_paragraph("in partial fulfillment of the requirements for the award of the degree of", font="F3", size=10)
    builder.add_heading("MASTER OF COMPUTER APPLICATIONS", level=1)
    builder.current_y -= 25
    builder.add_paragraph("Submitted by:", font="F1", size=11)
    builder.add_heading(CANDIDATE_NAME, level=2)
    builder.add_paragraph(f"USN: {USN}", font="F1", size=10.5)
    builder.current_y -= 25
    builder.add_paragraph("Under the Guidance of:", font="F1", size=11)
    builder.add_heading(INTERNAL_GUIDE, level=2)
    builder.current_y -= 35
    builder.add_heading(DEPARTMENT.upper(), level=2)
    builder.add_heading(INSTITUTION.upper(), level=1)
    builder.add_paragraph(f"Academic Year: {ACADEMIC_YEAR}", font="F1", size=11)
    builder.new_page()

    # Declaration
    builder.add_heading("DECLARATION", level=1, track_key="DECL")
    builder.add_paragraph(DECLARATION)
    builder.add_paragraph("Date: 25-11-2026")
    builder.add_paragraph("Place: Bengaluru")
    builder.current_y -= 15
    builder.add_paragraph("Signature of the Candidate: ___________________________")
    builder.add_paragraph(f"{CANDIDATE_NAME} ({USN})", font="F1", size=10)
    builder.new_page()

    # Acknowledgement
    builder.add_heading("ACKNOWLEDGEMENT", level=1, track_key="ACK")
    builder.add_paragraph(ACKNOWLEDGEMENT)
    builder.add_paragraph(CANDIDATE_NAME, font="F1", size=10.5)
    builder.new_page()

    # Abstract
    builder.add_heading("ABSTRACT", level=1, track_key="ABS")
    for p in ABSTRACT.split("\n\n"):
        builder.add_paragraph(p)
    builder.new_page()

    # Table of Contents
    builder.add_heading("TABLE OF CONTENTS", level=1, track_key="TOC")
    toc_rows = [
        ["Sl. No.", "Chapter / Section Title", "Page No."],
        ["-", "Declaration", "i"],
        ["-", "Acknowledgement", "ii"],
        ["-", "Abstract", "iii"],
        ["-", "List of Figures & Tables", "v"],
    ]
    for ch in CHAPTERS:
        toc_rows.append([ch["id"], ch["title"], str(tp.get(f"CH{ch['id']}", "-"))])
        for sec in ch["sections"]:
            toc_rows.append([sec["num"], sec["title"], str(tp.get(f"SEC{sec['num']}", "-"))])
    toc_rows.append(["-", "REFERENCES", str(tp.get("REF", "-"))])
    builder.add_table(toc_rows[0], toc_rows[1:], caption="")
    builder.new_page()

    # List of Figures & Tables
    builder.add_heading("LIST OF FIGURES & TABLES", level=1, track_key="LOFT")
    fig_rows = []
    for k, (_, cap) in DIAGRAM_MAP.items():
        fig_rows.append([cap.split(":")[0], cap.split(": ", 1)[1], str(tp.get(f"SEC{k}", "-"))])
    for fname, cap in SCREENSHOTS:
        fig_rows.append([cap.split(":")[0], cap.split(": ", 1)[1], str(tp.get("SEC6.3", "-"))])
    builder.add_table(["Figure No.", "Figure Caption", "Page No."], fig_rows, caption="List of Figures")
    
    tbl_rows = [
        ["Table 2.1", "Comparative Analysis between Existing Systems and CivicSense AI", str(tp.get("SEC2.1", "-"))],
        ["Table 7.1", "Comprehensive System Test Execution Matrix (176 Tests)", str(tp.get("SEC7.2", "-"))]
    ]
    builder.add_table(["Table No.", "Table Caption", "Page No."], tbl_rows, caption="List of Tables")
    builder.new_page()

    # Chapters
    for ch in CHAPTERS:
        builder.add_heading(ch["title"], level=1, track_key=f"CH{ch['id']}")
        for sec in ch["sections"]:
            builder.add_heading(f"{sec['num']} {sec['title']}", level=2, track_key=f"SEC{sec['num']}")
            for p in sec["content"]:
                builder.add_paragraph(p)

            if "table" in sec:
                tbl = sec["table"]
                builder.add_table(tbl["headers"], tbl["rows"], caption=tbl["caption"])

            if sec["num"] in DIAGRAM_MAP:
                fname, cap = DIAGRAM_MAP[sec["num"]]
                builder.add_image(fname, cap, load_pixels=load_pixels)

            if sec["num"] == "6.3":
                for fname, cap in SCREENSHOTS:
                    builder.add_image(fname, cap, load_pixels=load_pixels)

        builder.new_page()

    # References
    builder.add_heading("REFERENCES", level=1, track_key="REF")
    for ref in REFERENCES:
        builder.add_paragraph(f"[{ref['id']}] {ref['citation']}", font="F2", size=8.5, space_after=6.0)

    return builder

def generate_pdf(output_path: Path):
    # Pass 1: Measure exact page numbers without compressing images
    pass1 = populate_builder(toc_pages=None, load_pixels=False)
    exact_pages = pass1.tracked_pages
    # Pass 2: Build final PDF with exact page numbers and compressed images
    pass2 = populate_builder(toc_pages=exact_pages, load_pixels=True)
    pdf_bytes = build_pdf_binary(pass2)
    with open(output_path, "wb") as f:
        f.write(pdf_bytes)
    print(f"Generated PDF with {len(pass2.images)} embedded images and {len(pass2.pages_content)} pages at {output_path} ({len(pdf_bytes)} bytes)")
    return exact_pages

if __name__ == "__main__":
    out1 = Path(r"C:\Users\prath\OneDrive\Desktop\project\CivicSense_AI\CivicSense_AI_Final_Project_Report.pdf")
    out2 = Path(r"C:\Users\prath\OneDrive\Desktop\project\CivicSense_AI_Final_Project_Report.pdf")
    pages = generate_pdf(out1)
    generate_pdf(out2)
    print("Exact PDF page mappings:", pages)
