import os
import docx
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn
import win32com.client
import pypdf
import fitz

# Asset paths
ASSETS_DIR = r"c:\Users\Administrator\OneDrive\Desktop\mini project\synopsis_diagrams"
IMG_SEAL = os.path.join(ASSETS_DIR, "media", "image1.png")
IMG_EMBLEM = os.path.join(ASSETS_DIR, "media", "image2.png")

OUTPUT_DOCX = r"c:\Users\Administrator\OneDrive\Desktop\mini project\MILESTONE_1B_SYNOPSIS_APPROVAL_FORM_BLANK_STATUS.docx"
OUTPUT_PDF  = r"c:\Users\Administrator\OneDrive\Desktop\mini project\MILESTONE_1B_SYNOPSIS_APPROVAL_FORM_BLANK_STATUS.pdf"

doc = docx.Document()

# Page Margins: 0.45 in top/bottom, 0.55 in left/right (A4 portrait)
sec = doc.sections[0]
sec.page_width = Inches(8.27)
sec.page_height = Inches(11.69)
sec.top_margin = Inches(0.40)
sec.bottom_margin = Inches(0.40)
sec.left_margin = Inches(0.50)
sec.right_margin = Inches(0.50)

# Colors
COLOR_BORDER = "2E75B6"      # Medium Dark Blue for borders
COLOR_HEADER_BG = "BDD7EE"   # Light Blue for Section Headers
COLOR_TEXT_NAVY = RGBColor(0x0F, 0x24, 0x3E)
COLOR_TEXT_DARK = RGBColor(0x1F, 0x29, 0x37)

def set_cell_margins(cell, top=40, bottom=40, left=60, right=60):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(
        f'<w:tcMar {nsdecls("w")}>'
        f'<w:top w:w="{top}" w:type="dxa"/>'
        f'<w:bottom w:w="{bottom}" w:type="dxa"/>'
        f'<w:left w:w="{left}" w:type="dxa"/>'
        f'<w:right w:w="{right}" w:type="dxa"/>'
        f'</w:tcMar>'
    )
    tcPr.append(tcMar)

def set_cell_border(cell, **kwargs):
    tcPr = cell._tc.get_or_add_tcPr()
    tcBorders = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'<w:top w:val="{kwargs.get("top", "single")}" w:sz="{kwargs.get("top_sz", "8")}" w:space="0" w:color="{kwargs.get("color", COLOR_BORDER)}"/>'
        f'<w:left w:val="{kwargs.get("left", "single")}" w:sz="{kwargs.get("left_sz", "8")}" w:space="0" w:color="{kwargs.get("color", COLOR_BORDER)}"/>'
        f'<w:bottom w:val="{kwargs.get("bottom", "single")}" w:sz="{kwargs.get("bottom_sz", "8")}" w:space="0" w:color="{kwargs.get("color", COLOR_BORDER)}"/>'
        f'<w:right w:val="{kwargs.get("right", "single")}" w:sz="{kwargs.get("right_sz", "8")}" w:space="0" w:color="{kwargs.get("color", COLOR_BORDER)}"/>'
        f'</w:tcBorders>'
    )
    tcPr.append(tcBorders)

def set_cell_shading(cell, color_hex):
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{color_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shading)

# ==============================================================================
# HEADER: DUAL LOGOS + COLLEGE & DEPT BANNER
# ==============================================================================
t_head = doc.add_table(rows=1, cols=3)
t_head.alignment = WD_TABLE_ALIGNMENT.CENTER
t_head.autofit = False

# Widths: Left logo ~1.0 in, Center text ~5.27 in, Right logo ~1.0 in (Total = 7.27 in)
t_head.rows[0].cells[0].width = Inches(1.0)
t_head.rows[0].cells[1].width = Inches(5.27)
t_head.rows[0].cells[2].width = Inches(1.0)

# Remove all borders from header table
tblPr = t_head._tbl.tblPr
tblBorders = parse_xml(
    f'<w:tblBorders {nsdecls("w")}>'
    f'<w:top w:val="none"/>'
    f'<w:left w:val="none"/>'
    f'<w:bottom w:val="none"/>'
    f'<w:right w:val="none"/>'
    f'<w:insideH w:val="none"/>'
    f'<w:insideV w:val="none"/>'
    f'</w:tblBorders>'
)
tblPr.append(tblBorders)

# Left logo
c_l = t_head.rows[0].cells[0]
c_l.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
p_l = c_l.paragraphs[0]
p_l.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_l.paragraph_format.space_before = Pt(0)
p_l.paragraph_format.space_after = Pt(0)
if os.path.exists(IMG_SEAL):
    r_l = p_l.add_run()
    r_l.add_picture(IMG_SEAL, height=Inches(0.90))

# Center text
c_m = t_head.rows[0].cells[1]
c_m.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
p_m = c_m.paragraphs[0]
p_m.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_m.paragraph_format.space_before = Pt(0)
p_m.paragraph_format.space_after = Pt(1)
p_m.paragraph_format.line_spacing = 1.05

r_inst = p_m.add_run("MAHARAJA INSTITUTE OF TECHNOLOGY MYSORE\n")
r_inst.font.name = "Times New Roman"
r_inst.font.size = Pt(13)
r_inst.font.bold = True
r_inst.font.color.rgb = COLOR_TEXT_NAVY

r_dept = p_m.add_run("Department of Artificial Intelligence\n")
r_dept.font.name = "Times New Roman"
r_dept.font.size = Pt(11)
r_dept.font.bold = True
r_dept.font.color.rgb = COLOR_TEXT_NAVY

r_form = p_m.add_run("MILESTONE 1B - SYNOPSIS DISCUSSION & PRESENTATION APPROVAL FORM")
r_form.font.name = "Times New Roman"
r_form.font.size = Pt(10.5)
r_form.font.bold = True
r_form.font.color.rgb = COLOR_TEXT_NAVY

# Right logo
c_r = t_head.rows[0].cells[2]
c_r.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
p_r = c_r.paragraphs[0]
p_r.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_r.paragraph_format.space_before = Pt(0)
p_r.paragraph_format.space_after = Pt(0)
if os.path.exists(IMG_EMBLEM):
    r_r = p_r.add_run()
    r_r.add_picture(IMG_EMBLEM, height=Inches(0.90))

# Space after header
p_sp1 = doc.add_paragraph()
p_sp1.paragraph_format.space_before = Pt(0)
p_sp1.paragraph_format.space_after = Pt(3)

# ==============================================================================
# SECTION 1: 1. PROJECT TEAM DETAILS
# ==============================================================================
# We can create a unified styled table block
t1 = doc.add_table(rows=4, cols=2)
t1.alignment = WD_TABLE_ALIGNMENT.CENTER
t1.autofit = False

# Column widths: 3.635 in each (Total = 7.27 in)
col_w = Inches(3.635)
for row in t1.rows:
    for cell in row.cells:
        cell.width = col_w

# Row 0: Section 1 Header Banner (Merge Col 0 and Col 1)
c1_0 = t1.cell(0, 0)
c1_1 = t1.cell(0, 1)
c1_0.merge(c1_1)
set_cell_shading(c1_0, COLOR_HEADER_BG)
set_cell_margins(c1_0, top=40, bottom=40, left=60, right=60)
set_cell_border(c1_0, top="single", bottom="single", left="single", right="single", color=COLOR_BORDER)
p1_h = c1_0.paragraphs[0]
p1_h.paragraph_format.space_before = Pt(0)
p1_h.paragraph_format.space_after = Pt(0)
r1_h = p1_h.add_run("1. PROJECT TEAM DETAILS")
r1_h.font.name = "Times New Roman"
r1_h.font.size = Pt(10)
r1_h.font.bold = True
r1_h.font.color.rgb = COLOR_TEXT_NAVY

# Row 1: Team No. | Semester / Section
def format_field_cell(cell, label, val):
    set_cell_margins(cell, top=35, bottom=35, left=60, right=60)
    set_cell_border(cell, top="single", bottom="single", left="single", right="single", color=COLOR_BORDER)
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.05
    r_lbl = p.add_run(label + " ")
    r_lbl.font.name = "Times New Roman"
    r_lbl.font.size = Pt(9.5)
    r_lbl.font.bold = True
    r_lbl.font.color.rgb = COLOR_TEXT_NAVY
    
    r_val = p.add_run(val)
    r_val.font.name = "Times New Roman"
    r_val.font.size = Pt(9.5)
    r_val.font.color.rgb = COLOR_TEXT_DARK

format_field_cell(t1.cell(1, 0), "Project Team No.", "21")
format_field_cell(t1.cell(1, 1), "Semester / Section", "V Semester")

# Row 2: Student 1 | Student 2
format_field_cell(t1.cell(2, 0), "Student 1 Name & USN:", "Virat Tejas Gowda (4MH24CA059)")
format_field_cell(t1.cell(2, 1), "Student 2 Name & USN:", "Shashi Gowda D (4MH24CA048)")

# Row 3: Project Title (Merged across both columns)
c3_0 = t1.cell(3, 0)
c3_1 = t1.cell(3, 1)
c3_0.merge(c3_1)
format_field_cell(c3_0, "Project Title:", "SANKALP 360 — Intelligent Incident, Risk & Response Management Platform")

# Small space between Section 1 and Section 2
p_sp2 = doc.add_paragraph()
p_sp2.paragraph_format.space_before = Pt(0)
p_sp2.paragraph_format.space_after = Pt(3)

# ==============================================================================
# SECTION 2: 2. SYNOPSIS DISCUSSION WITH GUIDE
# ==============================================================================
# 1 header banner + 1 table header row + 8 component rows = 10 rows
t2 = doc.add_table(rows=10, cols=3)
t2.alignment = WD_TABLE_ALIGNMENT.CENTER
t2.autofit = False

# Column widths: Col 0: 2.6 in (36%), Col 1: 1.4 in (19%), Col 2: 3.27 in (45%)
w0 = Inches(2.55)
w1 = Inches(1.35)
w2 = Inches(3.37)

for row in t2.rows:
    row.cells[0].width = w0
    row.cells[1].width = w1
    row.cells[2].width = w2

# Row 0: Section 2 Header Banner (Merge all 3 cells)
c2_0 = t2.cell(0, 0)
c2_0.merge(t2.cell(0, 1)).merge(t2.cell(0, 2))
set_cell_shading(c2_0, COLOR_HEADER_BG)
set_cell_margins(c2_0, top=40, bottom=40, left=60, right=60)
set_cell_border(c2_0, top="single", bottom="single", left="single", right="single", color=COLOR_BORDER)
p2_h = c2_0.paragraphs[0]
p2_h.paragraph_format.space_before = Pt(0)
p2_h.paragraph_format.space_after = Pt(0)
r2_h = p2_h.add_run("2. SYNOPSIS DISCUSSION WITH GUIDE")
r2_h.font.name = "Times New Roman"
r2_h.font.size = Pt(10)
r2_h.font.bold = True
r2_h.font.color.rgb = COLOR_TEXT_NAVY

# Row 1: Column Headers
col_headers = [
    ("Synopsis Component", WD_ALIGN_PARAGRAPH.LEFT),
    ("Status", WD_ALIGN_PARAGRAPH.CENTER),
    ("Guide Remarks / Corrections", WD_ALIGN_PARAGRAPH.LEFT)
]

for col_idx, (h_text, align) in enumerate(col_headers):
    cell = t2.cell(1, col_idx)
    set_cell_margins(cell, top=35, bottom=35, left=60, right=60)
    set_cell_border(cell, top="single", bottom="single", left="single", right="single", color=COLOR_BORDER)
    set_cell_shading(cell, "F2F2F2")
    p = cell.paragraphs[0]
    p.alignment = align
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    r = p.add_run(h_text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(9.5)
    r.font.bold = True
    r.font.color.rgb = COLOR_TEXT_NAVY

# 8 Components
components = [
    "Abstract and Introduction",
    "Problem Statement",
    "Literature Survey and Research Gap",
    "Objectives",
    "Proposed Methodology",
    "System Architecture / Block Diagram",
    "Tools / Technologies and Expected Outcomes",
    "References and Synopsis Presentation PPT"
]

for i, comp_name in enumerate(components):
    row_idx = i + 2
    row = t2.rows[row_idx]
    
    # Col 0: Component Name
    c_comp = row.cells[0]
    set_cell_margins(c_comp, top=30, bottom=30, left=60, right=60)
    set_cell_border(c_comp, top="single", bottom="single", left="single", right="single", color=COLOR_BORDER)
    p_comp = c_comp.paragraphs[0]
    p_comp.paragraph_format.space_before = Pt(0)
    p_comp.paragraph_format.space_after = Pt(0)
    r_c = p_comp.add_run(comp_name)
    r_c.font.name = "Times New Roman"
    r_c.font.size = Pt(9.0)
    r_c.font.color.rgb = COLOR_TEXT_DARK
    
    # Col 1: Status
    # In student submission, marking Status as "Completed" (or clean empty if preferred)
    c_stat = row.cells[1]
    set_cell_margins(c_stat, top=30, bottom=30, left=60, right=60)
    set_cell_border(c_stat, top="single", bottom="single", left="single", right="single", color=COLOR_BORDER)
    p_stat = c_stat.paragraphs[0]
    p_stat.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_stat.paragraph_format.space_before = Pt(0)
    p_stat.paragraph_format.space_after = Pt(0)
    r_s = p_stat.add_run("")
    r_s.font.name = "Times New Roman"
    r_s.font.size = Pt(9.0)
    r_s.font.color.rgb = RGBColor(0x05, 0x96, 0x69) # Clean subtle green
    
    # Col 2: Guide Remarks / Corrections -> LEAVE COMPLETELY BLANK!
    c_rem = row.cells[2]
    set_cell_margins(c_rem, top=30, bottom=30, left=60, right=60)
    set_cell_border(c_rem, top="single", bottom="single", left="single", right="single", color=COLOR_BORDER)
    p_rem = c_rem.paragraphs[0]
    p_rem.paragraph_format.space_before = Pt(0)
    p_rem.paragraph_format.space_after = Pt(0)
    # Leave paragraph empty with standard font
    r_empty = p_rem.add_run("")
    r_empty.font.name = "Times New Roman"
    r_empty.font.size = Pt(9.0)

# Small space between Section 2 and Section 3
p_sp3 = doc.add_paragraph()
p_sp3.paragraph_format.space_before = Pt(0)
p_sp3.paragraph_format.space_after = Pt(3)

# ==============================================================================
# SECTION 3: 3. GUIDE APPROVAL FOR SYNOPSIS PRESENTATION
# ==============================================================================
t3 = doc.add_table(rows=3, cols=1)
t3.alignment = WD_TABLE_ALIGNMENT.CENTER
t3.autofit = False
t3.rows[0].cells[0].width = Inches(7.27)
t3.rows[1].cells[0].width = Inches(7.27)
t3.rows[2].cells[0].width = Inches(7.27)

# Row 0: Section 3 Header Banner
c3_h = t3.cell(0, 0)
set_cell_shading(c3_h, COLOR_HEADER_BG)
set_cell_margins(c3_h, top=40, bottom=40, left=60, right=60)
set_cell_border(c3_h, top="single", bottom="single", left="single", right="single", color=COLOR_BORDER)
p3_h = c3_h.paragraphs[0]
p3_h.paragraph_format.space_before = Pt(0)
p3_h.paragraph_format.space_after = Pt(0)
r3_h = p3_h.add_run("3. GUIDE APPROVAL FOR SYNOPSIS PRESENTATION")
r3_h.font.name = "Times New Roman"
r3_h.font.size = Pt(10)
r3_h.font.bold = True
r3_h.font.color.rgb = COLOR_TEXT_NAVY

# Row 1: Guide Decision Checkboxes (Leave checkboxes empty for guide!)
c3_dec = t3.cell(1, 0)
set_cell_margins(c3_dec, top=40, bottom=40, left=60, right=60)
set_cell_border(c3_dec, top="single", bottom="single", left="single", right="single", color=COLOR_BORDER)
p3_dec = c3_dec.paragraphs[0]
p3_dec.paragraph_format.space_before = Pt(0)
p3_dec.paragraph_format.space_after = Pt(0)
p3_dec.paragraph_format.line_spacing = 1.1

r_dec_lbl = p3_dec.add_run("Guide Decision:   ")
r_dec_lbl.font.name = "Times New Roman"
r_dec_lbl.font.size = Pt(9.5)
r_dec_lbl.font.bold = True
r_dec_lbl.font.color.rgb = COLOR_TEXT_NAVY

r_opt1 = p3_dec.add_run("☐ APPROVED FOR SYNOPSIS PRESENTATION      ")
r_opt1.font.name = "Times New Roman"
r_opt1.font.size = Pt(9.5)
r_opt1.font.bold = True
r_opt1.font.color.rgb = COLOR_TEXT_DARK

r_opt2 = p3_dec.add_run("☐ APPROVED AFTER CORRECTIONS      ")
r_opt2.font.name = "Times New Roman"
r_opt2.font.size = Pt(9.5)
r_opt2.font.bold = True
r_opt2.font.color.rgb = COLOR_TEXT_DARK

r_opt3 = p3_dec.add_run("☐ NOT APPROVED")
r_opt3.font.name = "Times New Roman"
r_opt3.font.size = Pt(9.5)
r_opt3.font.bold = True
r_opt3.font.color.rgb = COLOR_TEXT_DARK

# Row 2: Final Remarks / Corrections box (Leave blank space for guide handwriting!)
c3_rem = t3.cell(2, 0)
set_cell_margins(c3_rem, top=35, bottom=45, left=60, right=60)
set_cell_border(c3_rem, top="single", bottom="single", left="single", right="single", color=COLOR_BORDER)
p3_rem = c3_rem.paragraphs[0]
p3_rem.paragraph_format.space_before = Pt(0)
p3_rem.paragraph_format.space_after = Pt(0)

r_fin_lbl = p3_rem.add_run("Final Remarks / Corrections to be completed before presentation:\n\n\n\n")
r_fin_lbl.font.name = "Times New Roman"
r_fin_lbl.font.size = Pt(9.5)
r_fin_lbl.font.bold = False
r_fin_lbl.font.color.rgb = COLOR_TEXT_NAVY

# Small space between Section 3 and Section 4
p_sp4 = doc.add_paragraph()
p_sp4.paragraph_format.space_before = Pt(0)
p_sp4.paragraph_format.space_after = Pt(3)

# ==============================================================================
# SECTION 4: 4. CONFIRMATION
# ==============================================================================
t4 = doc.add_table(rows=2, cols=2)
t4.alignment = WD_TABLE_ALIGNMENT.CENTER
t4.autofit = False

t4.rows[0].cells[0].width = col_w
t4.rows[0].cells[1].width = col_w
t4.rows[1].cells[0].width = col_w
t4.rows[1].cells[1].width = col_w

# Row 0: Section 4 Header Banner (Merge Col 0 and Col 1)
c4_0 = t4.cell(0, 0)
c4_0.merge(t4.cell(0, 1))
set_cell_shading(c4_0, COLOR_HEADER_BG)
set_cell_margins(c4_0, top=40, bottom=40, left=60, right=60)
set_cell_border(c4_0, top="single", bottom="single", left="single", right="single", color=COLOR_BORDER)
p4_h = c4_0.paragraphs[0]
p4_h.paragraph_format.space_before = Pt(0)
p4_h.paragraph_format.space_after = Pt(0)
r4_h = p4_h.add_run("4. CONFIRMATION")
r4_h.font.name = "Times New Roman"
r4_h.font.size = Pt(10)
r4_h.font.bold = True
r4_h.font.color.rgb = COLOR_TEXT_NAVY

# Row 1: Signatures Box (Guide on Left, Coordinator on Right)
# Guide Signature
c_sig_g = t4.cell(1, 0)
set_cell_margins(c_sig_g, top=35, bottom=25, left=60, right=60)
set_cell_border(c_sig_g, top="single", bottom="single", left="single", right="single", color=COLOR_BORDER)
p_sig_g = c_sig_g.paragraphs[0]
p_sig_g.paragraph_format.space_before = Pt(0)
p_sig_g.paragraph_format.space_after = Pt(0)
p_sig_g.paragraph_format.line_spacing = 1.05

# Generous blank space for physical signature
r_g_space = p_sig_g.add_run("\n\n\n\n")

r_g_lbl = p_sig_g.add_run("Project Guide Signature\n")
r_g_lbl.font.name = "Times New Roman"
r_g_lbl.font.size = Pt(9.5)
r_g_lbl.font.bold = True
r_g_lbl.font.color.rgb = COLOR_TEXT_NAVY

r_g_name = p_sig_g.add_run("Prof. Nisarga G\nAssistant Professor, Dept. of AI")
r_g_name.font.name = "Times New Roman"
r_g_name.font.size = Pt(8.5)
r_g_name.font.color.rgb = COLOR_TEXT_DARK

# Coordinator Signature
c_sig_c = t4.cell(1, 1)
set_cell_margins(c_sig_c, top=35, bottom=25, left=60, right=60)
set_cell_border(c_sig_c, top="single", bottom="single", left="single", right="single", color=COLOR_BORDER)
p_sig_c = c_sig_c.paragraphs[0]
p_sig_c.paragraph_format.space_before = Pt(0)
p_sig_c.paragraph_format.space_after = Pt(0)
p_sig_c.paragraph_format.line_spacing = 1.05

r_c_space = p_sig_c.add_run("\n\n\n\n")

r_c_lbl = p_sig_c.add_run("Project Coordinator Signature\n")
r_c_lbl.font.name = "Times New Roman"
r_c_lbl.font.size = Pt(9.5)
r_c_lbl.font.bold = True
r_c_lbl.font.color.rgb = COLOR_TEXT_NAVY

r_c_name = p_sig_c.add_run("Prof. Nayana N Murthy\nProject Coordinator, Dept. of AI")
r_c_name.font.name = "Times New Roman"
r_c_name.font.size = Pt(8.5)
r_c_name.font.color.rgb = COLOR_TEXT_DARK

# Note at Bottom
p_note = doc.add_paragraph()
p_note.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_note.paragraph_format.space_before = Pt(5)
p_note.paragraph_format.space_after = Pt(0)

r_note = p_note.add_run("Note: Synopsis presentations will be permitted only after approval by the respective Project Guide.")
r_note.font.name = "Times New Roman"
r_note.font.size = Pt(9.0)
r_note.font.bold = True
r_note.font.color.rgb = COLOR_TEXT_NAVY

# Save Document
doc.save(OUTPUT_DOCX)
print(f"Successfully generated Approval Form DOCX: {OUTPUT_DOCX}")

# Convert to PDF via Word COM
print("Converting to PDF via Word COM...")
word = win32com.client.Dispatch("Word.Application")
word.Visible = False
word.DisplayAlerts = 0

try:
    doc_word = word.Documents.Open(OUTPUT_DOCX)
    doc_word.SaveAs(OUTPUT_PDF, FileFormat=17) # 17 = wdFormatPDF
    doc_word.Close()
    print(f"Successfully converted to PDF: {OUTPUT_PDF}")
finally:
    word.Quit()

# Verify page count
reader = pypdf.PdfReader(OUTPUT_PDF)
page_count = len(reader.pages)
print(f"=== VERIFIED APPROVAL FORM PAGE COUNT: {page_count} PAGE(S) ===")
