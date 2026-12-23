import os
import pptx
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
import win32com.client
import fitz

# ==============================================================================
# COLOR PALETTE DEFINITION
# ==============================================================================
NAVY_DARK    = RGBColor(15, 23, 42)     # #0F172A (Deep Navy / Charcoal)
NAVY_PRIMARY = RGBColor(27, 54, 93)     # #1B365D (MIT Institutional Navy)
BLUE_ACCENT  = RGBColor(37, 99, 235)    # #2563EB (Vibrant Accent Blue)
BLUE_LIGHT   = RGBColor(239, 246, 255)  # #EFF6FF (Light Blue Tint)
SLATE_DARK   = RGBColor(30, 41, 59)     # #1E293B (Primary Text)
SLATE_MUTED  = RGBColor(71, 85, 105)    # #475569 (Secondary Text)
BG_LIGHT     = RGBColor(248, 250, 252)  # #F8FAFC (Slide Canvas)
CARD_BG      = RGBColor(255, 255, 255)  # #FFFFFF (Card Surface)
CARD_BORDER  = RGBColor(226, 232, 240)  # #E2E8F0 (Subtle Border)
GREEN_ACCENT = RGBColor(16, 185, 129)   # #10B981 (Success / Implemented)
AMBER_ACCENT = RGBColor(245, 158, 11)   # #F59E0B (In Progress / Milestone)
RED_ACCENT   = RGBColor(220, 38, 38)    # #DC2626 (Risk / Severe Bottlenecks)

# Asset Paths
ASSETS_DIR = r"c:\Users\Administrator\OneDrive\Desktop\mini project\synopsis_diagrams"
IMG_SEAL = os.path.join(ASSETS_DIR, "media", "image1.png")
IMG_EMBLEM = os.path.join(ASSETS_DIR, "media", "image2.png")
IMG_ARCH = os.path.join(ASSETS_DIR, "architecture_diagram.png")
IMG_WORKFLOW = os.path.join(ASSETS_DIR, "workflow_diagram.png")
IMG_GANTT = os.path.join(ASSETS_DIR, "gantt_chart.png")

OUTPUT_PPTX = r"c:\Users\Administrator\OneDrive\Desktop\mini project\SANKALP_360_Project_Presentation.pptx"
OUTPUT_PDF  = r"c:\Users\Administrator\OneDrive\Desktop\mini project\SANKALP_360_Project_Presentation.pdf"

# Helper for run text in python-pptx
def add_run_text(paragraph, text=""):
    r = paragraph.add_run()
    if text:
        r.text = str(text)
    return r

# Initialize Presentation (16:9 Widescreen)
prs = pptx.Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
blank_layout = prs.slide_layouts[6]

def set_slide_background(slide, color=BG_LIGHT):
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    bg.fill.solid()
    bg.fill.fore_color.rgb = color
    bg.line.fill.background()
    return bg

def add_header(slide, title, category, slide_num, total_slides=20):
    # Top header bar (Height 1.18 in)
    top_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(1.18))
    top_bar.fill.solid()
    top_bar.fill.fore_color.rgb = CARD_BG
    top_bar.line.color.rgb = CARD_BORDER
    top_bar.line.width = Pt(1)

    # Accent top strip
    strip = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(0.06))
    strip.fill.solid()
    strip.fill.fore_color.rgb = BLUE_ACCENT
    strip.line.fill.background()

    # Category Pill
    pill = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(0.18), Inches(2.5), Inches(0.28))
    pill.fill.solid()
    pill.fill.fore_color.rgb = BLUE_LIGHT
    pill.line.color.rgb = BLUE_ACCENT
    pill.line.width = Pt(0.75)
    tf_p = pill.text_frame
    tf_p.vertical_anchor = MSO_ANCHOR.MIDDLE
    p_p = tf_p.paragraphs[0]
    p_p.alignment = PP_ALIGN.CENTER
    r_p = add_run_text(p_p, category.upper())
    r_p.font.name = "Arial"
    r_p.font.size = Pt(9.5)
    r_p.font.bold = True
    r_p.font.color.rgb = BLUE_ACCENT

    # Title Text (Comfortable 24 pt)
    tb = slide.shapes.add_textbox(Inches(0.78), Inches(0.48), Inches(9.8), Inches(0.62))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    r = add_run_text(p, title)
    r.font.name = "Arial"
    r.font.size = Pt(24)
    r.font.bold = True
    r.font.color.rgb = NAVY_PRIMARY

    # Header Logo (MIT Emblem)
    if os.path.exists(IMG_EMBLEM):
        slide.shapes.add_picture(IMG_EMBLEM, Inches(12.15), Inches(0.16), height=Inches(0.82))

    # Bottom Footer
    foot_line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(7.02), Inches(11.733), Pt(1))
    foot_line.fill.solid()
    foot_line.fill.fore_color.rgb = CARD_BORDER
    foot_line.line.fill.background()

    tb_f = slide.shapes.add_textbox(Inches(0.8), Inches(7.06), Inches(9.0), Inches(0.35))
    tf_f = tb_f.text_frame
    p_f = tf_f.paragraphs[0]
    r_f = add_run_text(p_f, "SANKALP 360 | Project Team 21 | Dept. of Artificial Intelligence, MIT Mysore")
    r_f.font.name = "Calibri"
    r_f.font.size = Pt(10.5)
    r_f.font.color.rgb = SLATE_MUTED

    tb_num = slide.shapes.add_textbox(Inches(11.0), Inches(7.06), Inches(1.5), Inches(0.35))
    tf_num = tb_num.text_frame
    p_num = tf_num.paragraphs[0]
    p_num.alignment = PP_ALIGN.RIGHT
    r_num = add_run_text(p_num, f"{slide_num} / {total_slides}")
    r_num.font.name = "Arial"
    r_num.font.size = Pt(11)
    r_num.font.bold = True
    r_num.font.color.rgb = BLUE_ACCENT

# Standard Card Helper with Comfortable Fonts (15-16pt title, 12-12.5pt body)
def add_card(slide, left, top, width, height, title, items, badge="", badge_color=BLUE_ACCENT, bg=CARD_BG, title_size=15.5, body_size=12.0, space_before=6):
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    card.fill.solid()
    card.fill.fore_color.rgb = bg
    card.line.color.rgb = CARD_BORDER
    card.line.width = Pt(1)

    tb = slide.shapes.add_textbox(left + Inches(0.22), top + Inches(0.18), width - Inches(0.44), height - Inches(0.36))
    tf = tb.text_frame
    tf.word_wrap = True

    # Title paragraph
    p0 = tf.paragraphs[0]
    r_t = add_run_text(p0, title)
    r_t.font.name = "Arial"
    r_t.font.size = Pt(title_size)
    r_t.font.bold = True
    r_t.font.color.rgb = NAVY_PRIMARY

    if badge:
        r_b = add_run_text(p0, f"  [{badge}]")
        r_b.font.name = "Arial"
        r_b.font.size = Pt(10.5)
        r_b.font.bold = True
        r_b.font.color.rgb = badge_color

    for item in items:
        p = tf.add_paragraph()
        p.space_before = Pt(space_before)
        p.line_spacing = 1.15
        p.level = 0
        r_bullet = add_run_text(p, "▪ ")
        r_bullet.font.name = "Arial"
        r_bullet.font.size = Pt(body_size)
        r_bullet.font.bold = True
        r_bullet.font.color.rgb = BLUE_ACCENT

        if isinstance(item, tuple):
            r_bold = add_run_text(p, item[0] + ": ")
            r_bold.font.name = "Calibri"
            r_bold.font.size = Pt(body_size + 0.5)
            r_bold.font.bold = True
            r_bold.font.color.rgb = SLATE_DARK
            
            r_desc = add_run_text(p, item[1])
            r_desc.font.name = "Calibri"
            r_desc.font.size = Pt(body_size)
            r_desc.font.color.rgb = SLATE_MUTED
        else:
            r_txt = add_run_text(p, item)
            r_txt.font.name = "Calibri"
            r_txt.font.size = Pt(body_size)
            r_txt.font.color.rgb = SLATE_MUTED

# ==============================================================================
# SLIDE 1: TITLE SLIDE (MAHARAJA INSTITUTE OF TECHNOLOGY MYSORE)
# ==============================================================================
s1 = prs.slides.add_slide(blank_layout)
set_slide_background(s1, NAVY_DARK)

# Background subtle decorative gradient / box
bg_box = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(0.7), Inches(11.733), Inches(6.1))
bg_box.fill.solid()
bg_box.fill.fore_color.rgb = RGBColor(18, 30, 49)
bg_box.line.color.rgb = RGBColor(30, 58, 95)
bg_box.line.width = Pt(1.5)

# Logos
if os.path.exists(IMG_SEAL):
    s1.shapes.add_picture(IMG_SEAL, Inches(1.3), Inches(1.0), height=Inches(1.2))
if os.path.exists(IMG_EMBLEM):
    s1.shapes.add_picture(IMG_EMBLEM, Inches(10.7), Inches(1.0), height=Inches(1.2))

# College & Dept Header
tb_inst = s1.shapes.add_textbox(Inches(2.5), Inches(0.95), Inches(8.33), Inches(1.3))
tf_inst = tb_inst.text_frame
tf_inst.word_wrap = True
p = tf_inst.paragraphs[0]
p.alignment = PP_ALIGN.CENTER
r = add_run_text(p, "MAHARAJA INSTITUTE OF TECHNOLOGY MYSORE\n")
r.font.name = "Arial"
r.font.size = Pt(20)
r.font.bold = True
r.font.color.rgb = RGBColor(255, 255, 255)

r2 = add_run_text(p, "DEPARTMENT OF ARTIFICIAL INTELLIGENCE\n")
r2.font.name = "Arial"
r2.font.size = Pt(14)
r2.font.bold = True
r2.font.color.rgb = RGBColor(147, 197, 253)

r3 = add_run_text(p, "MINI-PROJECT SYNOPSIS PRESENTATION — ACADEMIC YEAR 2025–2026")
r3.font.name = "Calibri"
r3.font.size = Pt(12)
r3.font.bold = True
r3.font.color.rgb = RGBColor(203, 213, 225)

# Project Title Banner Box
title_box = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.3), Inches(2.40), Inches(10.733), Inches(1.65))
title_box.fill.solid()
title_box.fill.fore_color.rgb = NAVY_PRIMARY
title_box.line.color.rgb = BLUE_ACCENT
title_box.line.width = Pt(2)
tf_t = title_box.text_frame
tf_t.vertical_anchor = MSO_ANCHOR.MIDDLE
p_t0 = tf_t.paragraphs[0]
p_t0.alignment = PP_ALIGN.CENTER
r_t0 = add_run_text(p_t0, "SANKALP 360\n")
r_t0.font.name = "Arial"
r_t0.font.size = Pt(34)
r_t0.font.bold = True
r_t0.font.color.rgb = RGBColor(255, 255, 255)

p_t1 = tf_t.add_paragraph()
p_t1.alignment = PP_ALIGN.CENTER
r_t1 = add_run_text(p_t1, "Intelligent Incident, Risk & Response Management Platform")
r_t1.font.name = "Arial"
r_t1.font.size = Pt(17)
r_t1.font.bold = True
r_t1.font.color.rgb = RGBColor(147, 197, 253)

# Metadata Columns: Students, Guide, Coordinator
col_w = Inches(3.45)
lefts = [Inches(1.2), Inches(4.95), Inches(8.65)]

# Students Box
b_s = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, lefts[0], Inches(4.25), col_w, Inches(2.35))
b_s.fill.solid()
b_s.fill.fore_color.rgb = RGBColor(24, 38, 59)
b_s.line.color.rgb = RGBColor(45, 75, 115)
tf_s = b_s.text_frame
tf_s.word_wrap = True
p = tf_s.paragraphs[0]
r = add_run_text(p, "STUDENT INVESTIGATORS\n")
r.font.name = "Arial"
r.font.size = Pt(12)
r.font.bold = True
r.font.color.rgb = RGBColor(147, 197, 253)

p2 = tf_s.add_paragraph()
p2.space_before = Pt(6)
r = add_run_text(p2, "1. Virat Tejas Gowda\n")
r.font.size = Pt(12.5)
r.font.bold = True
r.font.color.rgb = RGBColor(255, 255, 255)
r = add_run_text(p2, "   USN: 4MH24CA059\n")
r.font.size = Pt(11.5)
r.font.color.rgb = RGBColor(203, 213, 225)
r = add_run_text(p2, "2. Shashi Gowda D\n")
r.font.size = Pt(12.5)
r.font.bold = True
r.font.color.rgb = RGBColor(255, 255, 255)
r = add_run_text(p2, "   USN: 4MH24CA048\n")
r.font.size = Pt(11.5)
r.font.color.rgb = RGBColor(203, 213, 225)
r = add_run_text(p2, "Team No.: 21  |  IV Sem MCA 'A'")
r.font.size = Pt(11)
r.font.bold = True
r.font.color.rgb = RGBColor(52, 211, 153)

# Guide Box
b_g = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, lefts[1], Inches(4.25), col_w, Inches(2.35))
b_g.fill.solid()
b_g.fill.fore_color.rgb = RGBColor(24, 38, 59)
b_g.line.color.rgb = RGBColor(45, 75, 115)
tf_g = b_g.text_frame
tf_g.word_wrap = True
p = tf_g.paragraphs[0]
r = add_run_text(p, "PROJECT GUIDE\n")
r.font.name = "Arial"
r.font.size = Pt(12)
r.font.bold = True
r.font.color.rgb = RGBColor(147, 197, 253)

p2 = tf_g.add_paragraph()
p2.space_before = Pt(8)
r = add_run_text(p2, "Prof. Nisarga G\n")
r.font.size = Pt(14)
r.font.bold = True
r.font.color.rgb = RGBColor(255, 255, 255)
r = add_run_text(p2, "Assistant Professor\n")
r.font.size = Pt(11.5)
r.font.color.rgb = RGBColor(203, 213, 225)
r = add_run_text(p2, "Department of Artificial Intelligence\n")
r.font.size = Pt(11)
r.font.color.rgb = RGBColor(203, 213, 225)
r = add_run_text(p2, "Maharaja Institute of Technology, Mysore")
r.font.size = Pt(10.5)
r.font.color.rgb = RGBColor(148, 163, 184)

# Coordinator Box
b_c = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, lefts[2], Inches(4.25), col_w, Inches(2.35))
b_c.fill.solid()
b_c.fill.fore_color.rgb = RGBColor(24, 38, 59)
b_c.line.color.rgb = RGBColor(45, 75, 115)
tf_c = b_c.text_frame
tf_c.word_wrap = True
p = tf_c.paragraphs[0]
r = add_run_text(p, "PROJECT COORDINATOR\n")
r.font.name = "Arial"
r.font.size = Pt(12)
r.font.bold = True
r.font.color.rgb = RGBColor(147, 197, 253)

p2 = tf_c.add_paragraph()
p2.space_before = Pt(8)
r = add_run_text(p2, "Prof. Nayana N Murthy\n")
r.font.size = Pt(14)
r.font.bold = True
r.font.color.rgb = RGBColor(255, 255, 255)
r = add_run_text(p2, "Project Coordinator\n")
r.font.size = Pt(11.5)
r.font.color.rgb = RGBColor(203, 213, 225)
r = add_run_text(p2, "Department of Artificial Intelligence\n")
r.font.size = Pt(11)
r.font.color.rgb = RGBColor(203, 213, 225)
r = add_run_text(p2, "Maharaja Institute of Technology, Mysore")
r.font.size = Pt(10.5)
r.font.color.rgb = RGBColor(148, 163, 184)


# ==============================================================================
# SLIDE 2: EXECUTIVE PRESENTATION AGENDA
# ==============================================================================
s2 = prs.slides.add_slide(blank_layout)
set_slide_background(s2)
add_header(s2, "Executive Presentation Roadmap", "Agenda", 2)

agenda_items = [
    ("01", "Context & Problem Definition", "Alert storm proliferation, cognitive fatigue, and mathematical formulation."),
    ("02", "Base Paper Analysis", "Deep review of CampusIssueMiner (IEEE 2025), relevance and enterprise limitations."),
    ("03", "Research Gaps & Objectives", "Commercial deficiencies (ServiceNow/Jira) and 6 SMART technical objectives."),
    ("04", "Proposed Methodology & Lifecycle", "8-stage cognitive incident pipeline from ingestion to SOC2 compliance audit."),
    ("05", "Core Algorithmic Formulations", "Multi-factor risk matrix, dense vector cosine deduplication, and dynamic SLAs."),
    ("06", "4-Tier System Architecture", "Decoupled blueprint: Presentation, API Gateway, BullMQ Queue, AI/NLP engine."),
    ("07", "Implementation Status (Milestone 1)", "Verified Next.js/TypeScript prototype vs. planned backend architecture."),
    ("08", "Timeline, WBS & Team Roles", "16-week Gantt schedule and division of responsibilities between student leads.")
]

for i, (num, title, desc) in enumerate(agenda_items):
    r_idx = i // 2
    c_idx = i % 2
    x = Inches(0.8) + c_idx * Inches(5.95)
    y = Inches(1.38) + r_idx * Inches(1.35)
    
    card = s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, Inches(5.75), Inches(1.24))
    card.fill.solid()
    card.fill.fore_color.rgb = CARD_BG
    card.line.color.rgb = CARD_BORDER
    card.line.width = Pt(1)
    
    # Num circle
    num_box = s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x + Inches(0.18), y + Inches(0.20), Inches(0.88), Inches(0.84))
    num_box.fill.solid()
    num_box.fill.fore_color.rgb = BLUE_LIGHT
    num_box.line.color.rgb = BLUE_ACCENT
    tf_n = num_box.text_frame
    tf_n.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf_n.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = add_run_text(p, num)
    r.font.name = "Arial"
    r.font.size = Pt(18)
    r.font.bold = True
    r.font.color.rgb = BLUE_ACCENT
    
    tb = s2.shapes.add_textbox(x + Inches(1.20), y + Inches(0.12), Inches(4.35), Inches(1.0))
    tf = tb.text_frame
    tf.word_wrap = True
    p0 = tf.paragraphs[0]
    r0 = add_run_text(p0, title)
    r0.font.name = "Arial"
    r0.font.size = Pt(14)
    r0.font.bold = True
    r0.font.color.rgb = NAVY_PRIMARY
    
    p1 = tf.add_paragraph()
    p1.space_before = Pt(4)
    r1 = add_run_text(p1, desc)
    r1.font.name = "Calibri"
    r1.font.size = Pt(11.5)
    r1.font.color.rgb = SLATE_MUTED


# ==============================================================================
# SLIDE 3: INTRODUCTION & OPERATIONAL BACKGROUND
# ==============================================================================
s3 = prs.slides.add_slide(blank_layout)
set_slide_background(s3)
add_header(s3, "Background & Operational Motivation", "Introduction", 3)

add_card(
    s3, Inches(0.8), Inches(1.4), Inches(3.7), Inches(5.35),
    "1. Cloud Microservice Sprawl",
    [
        ("Distributed Complexity", "Enterprises deploy hundreds of interdependent cloud services, producing millions of metrics and event streams."),
        ("Multi-Cloud Monitoring", "Alerts arrive concurrently from Datadog, CloudWatch, Prometheus, SIEM, and user tickets."),
        ("High-Velocity Releases", "Continuous CI/CD deployments trigger frequent transient faults and configuration drift.")
    ],
    badge="Industry Challenge",
    title_size=16, body_size=12.5, space_before=8
)

add_card(
    s3, Inches(4.8), Inches(1.4), Inches(3.7), Inches(5.35),
    "2. Human Cognitive Overload",
    [
        ("Severe Alert Fatigue", "On-call engineers are inundated by thousands of low-value, duplicate notifications daily."),
        ("Manual Triage Bottleneck", "Teams spend 60%+ of critical incident downtime manually parsing logs and identifying root causes."),
        ("Burnout & Churn", "Continuous night pages and subjective routing create severe on-call squad friction.")
    ],
    badge="Human Factor",
    badge_color=RED_ACCENT,
    title_size=16, body_size=12.5, space_before=8
)

add_card(
    s3, Inches(8.8), Inches(1.4), Inches(3.7), Inches(5.35),
    "3. The SANKALP 360 Vision",
    [
        ("Intelligent Ingestion", "Normalizes unstructured complaints and multi-channel monitoring alerts into a single stream."),
        ("Cognitive Synthesis", "Zero-shot LLM classification combined with deterministic fallback rules and vector deduplication."),
        ("Auditable Governance", "Automates SLA countdowns, on-call dispatching, and SOC2-compliant cryptographic logs.")
    ],
    badge="Proposed Solution",
    badge_color=GREEN_ACCENT,
    title_size=16, body_size=12.5, space_before=8
)


# ==============================================================================
# SLIDE 4: PROBLEM STATEMENT & BOTTLENECKS
# ==============================================================================
s4 = prs.slides.add_slide(blank_layout)
set_slide_background(s4)
add_header(s4, "Formal Problem Definition & Operational Bottlenecks", "Problem Statement", 4)

add_card(
    s4, Inches(0.8), Inches(1.4), Inches(4.7), Inches(5.35),
    "Mathematical Formulation",
    [
        ("Input Space (I)", "High-dimensional, noisy, unstructured stream of operational signals containing text, error logs, and stack traces."),
        ("Mapping Objective", "Synthesize a deterministic mapping function T: I -> {C, S, R, Q, D, A} maximizing precision and minimizing MTTR."),
        ("C (Category)", "Application, Infrastructure, Security, Database, Network, or Compliance domain."),
        ("S (Severity)", "Base disruption level: Critical, High, Medium, Low."),
        ("R (Risk Score)", "Normalized risk index from blast radius and customer exposure."),
        ("Q (Squad)", "Optimal on-call team based on real-time availability and load."),
        ("D (Deadline)", "Legally binding SLA mitigation deadline."),
        ("A (Audit Chain)", "Cryptographically verifiable lifecycle event ledger.")
    ],
    badge="Formal Definition",
    title_size=16, body_size=12, space_before=5
)

add_card(
    s4, Inches(5.8), Inches(1.4), Inches(6.733), Inches(5.35),
    "Five Critical Bottlenecks in Existing ITSM",
    [
        ("1. Unfiltered Alert Storm Flooding", "A single upstream microservice failure triggers hundreds of secondary alerts, paralyzing responders."),
        ("2. Subjective & Inconsistent Triage", "Tickets are routed based on subjective human interpretations, leading to 25–40% misdirected assignments."),
        ("3. Redundant Duplicate Ticket Creation", "Multiple users and monitors submit identical reports, causing parallel investigations and wasted hours."),
        ("4. Passive SLA Tracking & Financial Breaches", "Existing platforms monitor SLAs retrospectively, lacking predictive breach warnings and escalation ladders."),
        ("5. Fragmented Audit Trails & Compliance Gaps", "Incident notes and remediation timelines are scattered across Slack, Jira, and email silos.")
    ],
    badge="Critical Vulnerabilities",
    badge_color=RED_ACCENT,
    title_size=16, body_size=12.5, space_before=7
)


# ==============================================================================
# SLIDE 5: BASE PAPER REVIEW (CAMPUSISSUEMINER)
# ==============================================================================
s5 = prs.slides.add_slide(blank_layout)
set_slide_background(s5)
add_header(s5, "Base Paper Review: CampusIssueMiner (IEEE 2025)", "Literature Survey", 5)

add_card(
    s5, Inches(0.8), Inches(1.4), Inches(11.733), Inches(1.6),
    "Base Paper Bibliographic Record",
    [
        ("Title", "CampusIssueMiner: Privacy-Preserving Triage of Code-Mixed Campus Grievances"),
        ("Authors & Conference", "T. Mohanraj and Visvasa Raja S. — 2025 5th Int. Conf. on Evolutionary Computing & Mobile Sustainable Networks (ICECMSN)"),
        ("Publication & DOI", "IEEE Xplore  |  DOI: 10.1109/ICECMSN68058.2025.11383400  |  Published: 2025"),
        ("Core Contribution", "Automated grievance classification pipeline handling informal, noisy, code-mixed natural language with privacy protection.")
    ],
    badge="Base Paper Anchor",
    badge_color=BLUE_ACCENT,
    title_size=16, body_size=12.5, space_before=4
)

add_card(
    s5, Inches(0.8), Inches(3.2), Inches(5.7), Inches(3.55),
    "Key Architectural Findings of Base Paper",
    [
        ("Privacy-Preserving Sanitization", "Demonstrated that automated PII masking (names, phone numbers, locations) at intake eliminates privacy risks without degrading classification accuracy."),
        ("Handling Informal Code-Mixed Text", "Investigated real-world stakeholder text intermingling vernacular languages (Tamil-English), proving domain tokenization outperforms standard bag-of-words."),
        ("Multi-Stage Neural Triage", "Proved neural sequence classification drastically cuts manual dispatcher dwell time and eliminates subjective routing bias.")
    ],
    badge="Empirical Insights",
    title_size=15.5, body_size=12, space_before=6
)

add_card(
    s5, Inches(6.8), Inches(3.2), Inches(5.733), Inches(3.55),
    "Direct Relevance to SANKALP 360",
    [
        ("Operational Signal Normalization", "Enterprise incident descriptions frequently mirror code-mixed informal text, mixing stack traces, jargon, and service acronyms."),
        ("Intake Credential Masking", "SANKALP 360 adopts CampusIssueMiner's privacy philosophy to scrub API keys, tokens, and credentials before text hits LLM workers."),
        ("Automated Routing Paradigm", "Validates the foundational premise that automated semantic triage is superior to manual dispatcher interpretation.")
    ],
    badge="Conceptual Adoption",
    badge_color=GREEN_ACCENT,
    title_size=15.5, body_size=12, space_before=6
)


# ==============================================================================
# SLIDE 6: ENTERPRISE SRE GAPS BEYOND BASE PAPER
# ==============================================================================
s6 = prs.slides.add_slide(blank_layout)
set_slide_background(s6)
add_header(s6, "Critical Limitations of Extending Campus Models to SRE", "Research Gap", 6)

gaps = [
    ("1. Dynamic SLA Countdown Timers",
     "Campus administrative grievances tolerate multi-day resolution windows. Enterprise cloud outages cost $5,000+/minute; SANKALP 360 requires active millisecond countdown engines and automated early-warning alerts."),
    ("2. Semantic Duplicate Suppression Under Alert Storms",
     "Campus portals assume submissions are independent. Distributed microservice failures produce massive cascading floods; SANKALP 360 implements dense vector embedding cosine clustering (threshold >= 0.85)."),
    ("3. Workload-Aware On-Call Squad Paging",
     "Campus systems route tickets to static departmental email inboxes. Enterprise SRE requires rotational on-call rosters, secondary backup tiers, active ticket balancing, and automated paging."),
    ("4. Sub-Second Deterministic Failover Architecture",
     "Campus systems tolerate batch processing delays. Mission-critical incident desks mandate strict deterministic rule fallbacks to guarantee sub-second classification even during cloud LLM API outages.")
]

for idx, (title, desc) in enumerate(gaps):
    r_idx = idx // 2
    c_idx = idx % 2
    x = Inches(0.8) + c_idx * Inches(5.95)
    y = Inches(1.4) + r_idx * Inches(2.7)
    
    add_card(
        s6, x, y, Inches(5.75), Inches(2.55),
        title,
        [desc],
        badge="Enterprise SRE Need",
        badge_color=AMBER_ACCENT,
        title_size=15, body_size=12.5, space_before=6
    )


# ==============================================================================
# SLIDE 7: STATE-OF-THE-ART LITERATURE COMPARISON MATRIX
# ==============================================================================
s7 = prs.slides.add_slide(blank_layout)
set_slide_background(s7)
add_header(s7, "State-of-the-Art Comparative Analysis Matrix", "Literature Survey", 7)

rows_count = 7
cols_count = 6
left = Inches(0.8)
top = Inches(1.4)
width = Inches(11.733)
height = Inches(5.35)

table_shape = s7.shapes.add_table(rows_count, cols_count, left, top, width, height)
tbl = table_shape.table
tbl.columns[0].width = Inches(2.35)
tbl.columns[1].width = Inches(1.85)
tbl.columns[2].width = Inches(1.95)
tbl.columns[3].width = Inches(1.90)
tbl.columns[4].width = Inches(1.85)
tbl.columns[5].width = Inches(1.833)

headers = ["Research Work / Authors", "Privacy / PII Masking", "Triage / NLP Technique", "Duplicate Detection", "SLA Governance", "Audit Trail"]
matrix_data = [
    ["Mohanraj & Raja (2025) [Base]", "High (Campus PII)", "Multi-Stage Code-Mixed NLP", "None (Independent)", "None (Static Desk)", "Basic DB Logs"],
    ["Chen et al. (2021)", "None", "Deep BiRNN Bug Triage", "Basic Lexical TF-IDF", "None", "None"],
    ["Hao et al. (2023)", "None", "Sentence Transformer Vectors", "Cosine Clustering (>0.82)", "None", "Local Logs"],
    ["Gupta et al. (2022)", "None", "Decision Tree Classification", "None", "Cox Survival SLA Risk", "Relational DB"],
    ["Zhang et al. (2024)", "Moderate", "Zero-Shot LLM Diagnostics", "None", "Static Timeout", "Prompt Logs"],
    ["SANKALP 360 [Proposed]", "Automated Regex/Mask", "Zero-Shot LLM + Rules Fallback", "Vector Cosine (>=0.85)", "Active Redis Countdown", "SOC2 Cryptographic"]
]

for col_idx, h in enumerate(headers):
    cell = tbl.cell(0, col_idx)
    cell.fill.solid()
    cell.fill.fore_color.rgb = NAVY_PRIMARY
    p = cell.text_frame.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = add_run_text(p, h)
    r.font.name = "Arial"
    r.font.size = Pt(11)
    r.font.bold = True
    r.font.color.rgb = RGBColor(255, 255, 255)

for row_idx, r_data in enumerate(matrix_data):
    is_proposed = (row_idx == len(matrix_data) - 1)
    bg_c = BLUE_LIGHT if is_proposed else (CARD_BG if row_idx % 2 == 0 else RGBColor(241, 245, 249))
    for col_idx, val in enumerate(r_data):
        cell = tbl.cell(row_idx + 1, col_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = bg_c
        p = cell.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER if col_idx > 0 else PP_ALIGN.LEFT
        r = add_run_text(p, val)
        r.font.name = "Calibri"
        r.font.size = Pt(11)
        if is_proposed:
            r.font.bold = True
            r.font.color.rgb = BLUE_ACCENT if col_idx == 0 else NAVY_PRIMARY
        else:
            r.font.color.rgb = SLATE_DARK


# ==============================================================================
# SLIDE 8: RESEARCH GAPS & COMMERCIAL DEFICIENCIES
# ==============================================================================
s8 = prs.slides.add_slide(blank_layout)
set_slide_background(s8)
add_header(s8, "Commercial Limitations & Identified Research Gaps", "Research Gap", 8)

add_card(
    s8, Inches(0.8), Inches(1.4), Inches(5.7), Inches(5.35),
    "Commercial ITSM Tool Limitations",
    [
        ("ServiceNow ITSM", "Excessive enterprise cost ($100+/user/month); requires multi-month consulting rollouts; proprietary configuration overhead."),
        ("Jira Service Management", "Relies heavily on fragile regex matching; easily broken by logging schema updates; static escalation rules."),
        ("PagerDuty & Opsgenie", "Specialized in alerting/paging, but lacks integrated dense vector duplicate clustering and SOC2 cryptographic audit chains."),
        ("Isolated Silos", "Monitoring alerts live in one tool, chat threads in Slack, and compliance logs in another, creating critical operational blind spots.")
    ],
    badge="Commercial Deficiencies",
    badge_color=RED_ACCENT,
    title_size=16, body_size=12.5, space_before=8
)

add_card(
    s8, Inches(6.8), Inches(1.4), Inches(5.733), Inches(5.35),
    "Three Foundational Research Gaps Addressed",
    [
        ("Gap 1: Dynamic Multi-Factor Risk Scoring", "Existing systems categorize severity from subjective reporter tags. A framework dynamically scoring severity, service tier, and customer blast radius into an objective risk metric is lacking."),
        ("Gap 2: Semantic Deduplication in Cascades", "Current deduplication relies on exact string equality or matching hostnames. Dense vector embedding cosine clustering across cascaded infrastructure outages remains unaddressed."),
        ("Gap 3: Hybrid Cognitive-Deterministic Failover", "Pure LLMs introduce API latency and non-determinism, while pure rules lack contextual understanding. A hybrid failover architecture with zero-shot classification and sub-second rule fallback is urgently required.")
    ],
    badge="Explicit Research Gaps",
    badge_color=BLUE_ACCENT,
    title_size=16, body_size=12.5, space_before=8
)


# ==============================================================================
# SLIDE 9: PROJECT AIM & SMART OBJECTIVES
# ==============================================================================
s9 = prs.slides.add_slide(blank_layout)
set_slide_background(s9)
add_header(s9, "Project Aim & Specific Technical Objectives", "Objectives", 9)

# Project Aim Banner
add_card(
    s9, Inches(0.8), Inches(1.4), Inches(11.733), Inches(1.25),
    "Primary Engineering Aim",
    [
        "To architect, build, and evaluate SANKALP 360 — an intelligent, high-performance incident and risk management platform that automates the complete operational lifecycle from ingestion to compliance post-mortem."
    ],
    badge="Core Aim",
    badge_color=BLUE_ACCENT,
    title_size=16, body_size=13.5, space_before=4
)

# 6 SMART Objectives Grid
objs = [
    ("Obj 1: Multi-Channel Gateway", "Asynchronous ingestion supporting REST API, Webhooks, and UI with automated PII masking."),
    ("Obj 2: Cognitive Hybrid Classifier", "Zero-shot LLM triage combined with deterministic rule fallbacks across six operational domains."),
    ("Obj 3: Dynamic Multi-Factor Risk", "Mathematically formulate risk scores (blast radius, customer exposure) to compute SLA deadlines."),
    ("Obj 4: Dense Vector Deduplication", "Implement semantic embedding cosine similarity (>= 0.85) to cluster cascaded outage alerts."),
    ("Obj 5: Workload-Aware Dispatching", "Automated ticket routing factoring on-call rotational rosters, backup leads, and squad capacity."),
    ("Obj 6: SLA Governance & Audit", "Active countdown timers, multi-tier escalation ladders, and SOC2-ready cryptographic audit trails.")
]

for idx, (title, desc) in enumerate(objs):
    r_idx = idx // 3
    c_idx = idx % 3
    x = Inches(0.8) + c_idx * Inches(3.95)
    y = Inches(2.85) + r_idx * Inches(1.95)
    
    add_card(
        s9, x, y, Inches(3.8), Inches(1.85),
        title,
        [desc],
        badge=f"SMART {idx+1}",
        badge_color=GREEN_ACCENT,
        title_size=14, body_size=12, space_before=5
    )


# ==============================================================================
# SLIDE 10: PROPOSED METHODOLOGY & 8-STAGE LIFECYCLE
# ==============================================================================
s10 = prs.slides.add_slide(blank_layout)
set_slide_background(s10)
add_header(s10, "The 8-Stage Cognitive Incident Response Pipeline", "Methodology", 10)

stages = [
    ("1. REPORT", "Multi-source ingest via Webhooks, REST, or Web Console; raw payload received."),
    ("2. UNDERSTAND", "Intake PII sanitization, credential scrubbing, and zero-shot entity extraction."),
    ("3. PRIORITIZE", "Multi-factor risk evaluation (blast radius + service tier) and SLA calculation."),
    ("4. ASSIGN", "Rotational on-call lookup, queue capacity balancing, and squad assignment."),
    ("5. TRACK", "Real-time countdown tracking, task breakdown checklist, and investigation logs."),
    ("6. ESCALATE", "Automated multi-tier escalation (75% warning, 100% breach notification)."),
    ("7. RESOLVE", "Interactive War Room collaboration, root-cause verification, and ticket closure."),
    ("8. ANALYZE", "Automated post-mortem synthesis, MTTR metrics, and cryptographic SOC2 audit pack.")
]

for idx, (title, desc) in enumerate(stages):
    r_idx = idx // 4
    c_idx = idx % 4
    x = Inches(0.8) + c_idx * Inches(2.95)
    y = Inches(1.4) + r_idx * Inches(2.65)
    
    add_card(
        s10, x, y, Inches(2.8), Inches(2.50),
        title,
        [desc],
        badge=f"Stage {idx+1}",
        badge_color=BLUE_ACCENT,
        title_size=15, body_size=12, space_before=6
    )


# ==============================================================================
# SLIDE 11: LIFECYCLE WORKFLOW DIAGRAM
# ==============================================================================
s11 = prs.slides.add_slide(blank_layout)
set_slide_background(s11)
add_header(s11, "Incident Lifecycle Dataflow & State Transitions", "Workflow", 11)

if os.path.exists(IMG_WORKFLOW):
    card_wf = s11.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.4), Inches(11.733), Inches(3.6))
    card_wf.fill.solid()
    card_wf.fill.fore_color.rgb = CARD_BG
    card_wf.line.color.rgb = CARD_BORDER
    s11.shapes.add_picture(IMG_WORKFLOW, Inches(1.0), Inches(1.5), width=Inches(11.333))

add_card(
    s11, Inches(0.8), Inches(5.20), Inches(5.7), Inches(1.70),
    "Ingestion to Assignment Dynamics",
    [
        "Ingests signals asynchronously with sub-second API acknowledgement.",
        "Zero-shot LLM extracts entities and vector embeddings link symptom alerts."
    ],
    badge="Early Lifecycle",
    title_size=15, body_size=12, space_before=4
)

add_card(
    s11, Inches(6.8), Inches(5.20), Inches(5.733), Inches(1.70),
    "Containment to Post-Mortem Governance",
    [
        "Background Redis workers monitor elapsed time against SLA thresholds.",
        "Generates immutable audit event packets with one-click SOC2 export."
    ],
    badge="Governance",
    badge_color=GREEN_ACCENT,
    title_size=15, body_size=12, space_before=4
)


# ==============================================================================
# SLIDE 12: CORE MATHEMATICAL & ALGORITHMIC FORMULATIONS
# ==============================================================================
s12 = prs.slides.add_slide(blank_layout)
set_slide_background(s12)
add_header(s12, "Mathematical & Algorithmic Formulations", "Methodology", 12)

add_card(
    s12, Inches(0.8), Inches(1.4), Inches(5.7), Inches(5.35),
    "1. Multi-Factor Risk Formulation",
    [
        ("Mathematical Model", "R = w_s * S + w_i * I + w_t * T + w_e * E"),
        ("Weights Constraint", "w_s=0.35, w_i=0.30, w_t=0.20, w_e=0.15 (Sum = 1.0)"),
        ("S (Severity Score)", "Critical=4, High=3, Medium=2, Low=1"),
        ("I (Customer Impact)", "Global=4, Multi-Tenant=3, Single=2, Internal=1"),
        ("T (Service Tier)", "Tier-0 (Core API)=4, Tier-1=3, Tier-2=2, Tier-3=1"),
        ("E (Environment)", "Production=4, Staging=2, Development=1"),
        ("Priority SLAs", "P1 (R >= 3.5): 15m Resp, 1h Res  |  P2 (2.5-3.4): 30m Resp, 4h Res\nP3 (1.5-2.4): 2h Resp, 8h Res    |  P4 (R < 1.5): 4h Resp, 24h Res")
    ],
    badge="Risk Formula",
    title_size=16, body_size=12, space_before=6
)

add_card(
    s12, Inches(6.8), Inches(1.4), Inches(5.733), Inches(5.35),
    "2. Dense Vector Deduplication & Fallback",
    [
        ("Cosine Similarity Metric", "CosineSim(v_a, v_b) = (v_a . v_b) / (||v_a|| * ||v_b||)"),
        ("Clustering Threshold", "Threshold theta_dup >= 0.85 triggers duplicate suppression."),
        ("Parent-Child Linking", "Symptom alerts link to parent root incident without opening redundant tickets, expanding blast radius topology."),
        ("Deterministic Fallback Rule", "If LLM API latency > 1,500ms or HTTP 5xx occurs, triage instantly falls back to regex / keyword heuristic dictionary."),
        ("Workload Balancing Formula", "Assign to squad member with min active weighted tickets: W_s = Sum(w(P_j)).")
    ],
    badge="Algorithms",
    badge_color=BLUE_ACCENT,
    title_size=16, body_size=12, space_before=6
)


# ==============================================================================
# SLIDE 13: 4-TIER SYSTEM ARCHITECTURE BLUEPRINT
# ==============================================================================
s13 = prs.slides.add_slide(blank_layout)
set_slide_background(s13)
add_header(s13, "4-Tier Modular System Architecture Blueprint", "Architecture", 13)

if os.path.exists(IMG_ARCH):
    card_arch = s13.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.4), Inches(7.4), Inches(5.35))
    card_arch.fill.solid()
    card_arch.fill.fore_color.rgb = CARD_BG
    card_arch.line.color.rgb = CARD_BORDER
    s13.shapes.add_picture(IMG_ARCH, Inches(0.9), Inches(1.5), width=Inches(7.2))

add_card(
    s13, Inches(8.4), Inches(1.4), Inches(4.133), Inches(5.35),
    "Decoupled 4-Tier Blueprint",
    [
        ("Tier 1: Presentation Tier", "Next.js 14 Web Console, Webhook endpoints (Datadog/Prometheus), ChatOps bots."),
        ("Tier 2: API Gateway & Queue", "Node.js/Express gateway with Zod input validation, rate limiting, and Redis-backed BullMQ."),
        ("Tier 3: AI/NLP Triage Engine", "Zero-shot LLM triage worker, dense vector cosine deduplication, and deterministic rule engine."),
        ("Tier 4: Secure Data Storage", "PostgreSQL (Prisma ORM), Redis cache/pubsub, and S3 evidence object storage.")
    ],
    badge="System Blueprint",
    badge_color=NAVY_PRIMARY,
    title_size=16, body_size=12.5, space_before=8
)


# ==============================================================================
# SLIDE 14: CORE FUNCTIONAL MODULES
# ==============================================================================
s14 = prs.slides.add_slide(blank_layout)
set_slide_background(s14)
add_header(s14, "Six Core Functional Modules & Data Contracts", "Modules", 14)

modules = [
    ("Module 1: Ingestion Gateway", "Asynchronous ingest via REST/Webhooks; sanitizes PII and credentials using regex boundary tokenizers."),
    ("Module 2: Hybrid Classifier", "Classifies tickets into 6 domains (App, Infra, Sec, DB, Net, Compliance) with deterministic failover."),
    ("Module 3: Dynamic Risk Engine", "Computes multi-factor risk score R and binds SLA countdown timers according to blast radius."),
    ("Module 4: Workload Dispatcher", "Routes incidents to on-call squads via rotational schedules, balancing active queue load."),
    ("Module 5: SLA & Escalator", "Redis-backed timers track elapsed time; triggers amber alerts at 75% and red escalation at 100%."),
    ("Module 6: Audit & Compliance", "Generates immutable cryptographic log entries for all state transitions, ready for SOC2 export.")
]

for idx, (title, desc) in enumerate(modules):
    r_idx = idx // 2
    c_idx = idx % 2
    x = Inches(0.8) + c_idx * Inches(5.95)
    y = Inches(1.4) + r_idx * Inches(1.75)
    
    add_card(
        s14, x, y, Inches(5.75), Inches(1.65),
        title,
        [desc],
        badge=f"Module {idx+1}",
        badge_color=BLUE_ACCENT,
        title_size=14.5, body_size=12, space_before=4
    )


# ==============================================================================
# SLIDE 15: TECHNOLOGY STACK & DATABASE SCHEMA
# ==============================================================================
s15 = prs.slides.add_slide(blank_layout)
set_slide_background(s15)
add_header(s15, "Technology Stack & Relational Database Design", "Technology Stack", 15)

add_card(
    s15, Inches(0.8), Inches(1.4), Inches(5.7), Inches(5.35),
    "Production-Grade Technology Stack",
    [
        ("Frontend Framework", "Next.js 14 (App Router) + React 18 + TypeScript"),
        ("Styling & Icons", "Tailwind CSS + Lucide React (Enterprise Shell)"),
        ("Backend Runtime", "Node.js 20 LTS + Express.js API Gateway"),
        ("Message Broker", "Redis 7 + BullMQ Asynchronous Job Processing Queue"),
        ("Primary Database", "PostgreSQL 16 + Prisma ORM (Type-Safe Schema)"),
        ("AI / NLP Inference", "Zero-Shot LLM API + HuggingFace Sentence Transformers"),
        ("Security Protocols", "NextAuth.js, JWT, RBAC, bcrypt password hashing, AES-256")
    ],
    badge="Software Architecture",
    title_size=16, body_size=12.5, space_before=6
)

add_card(
    s15, Inches(6.8), Inches(1.4), Inches(5.733), Inches(5.35),
    "PostgreSQL Relational Schema Design",
    [
        ("Incident Entity", "UUID primary key, title, domain, priority, status, squad_id, SLA countdown, timestamps."),
        ("User & Squad Entities", "User accounts, roles (Commander, Responder, Viewer), on-call rotation schedules."),
        ("IncidentEvent (Audit)", "Immutable chronological log: actor, action, previous_state, new_state, hash."),
        ("SLAContract Entity", "Configurable response/resolution targets per priority tier with business hours logic."),
        ("EmbeddingIndex Table", "Vector embeddings (384-dim), cosine distance index (pgvector) for rapid deduplication.")
    ],
    badge="Relational Schema",
    badge_color=GREEN_ACCENT,
    title_size=16, body_size=12.5, space_before=7
)


# ==============================================================================
# SLIDE 16: IMPLEMENTATION STATUS (MILESTONE 1 VS ROADMAP)
# ==============================================================================
s16 = prs.slides.add_slide(blank_layout)
set_slide_background(s16)
add_header(s16, "Implementation Status: Milestone 1 vs. Planned Roadmap", "Project Status", 16)

add_card(
    s16, Inches(0.8), Inches(1.4), Inches(5.7), Inches(5.35),
    "Milestone 1: Implemented Foundation",
    [
        ("Enterprise Application Shell", "Next.js 14 + Tailwind CSS with responsive sidebar, header, and search navigation."),
        ("Real-Time KPI Dashboard", "Summary cards for Open, Critical, Overdue incidents and SLA compliance percentage."),
        ("Interactive Incident Desk", "Filterable table with multi-criteria search, category filters, and priority badges."),
        ("Validated New Incident Modal", "Client-side validation preventing empty submissions; instant state updates."),
        ("Fictional Enterprise Dataset", "Clearly labeled demo incidents across database, network, security, and app domains."),
        ("Zero Fake Integrations", "No claimed active database or fake AI; pure client state prototype verified.")
    ],
    badge="COMPLETED (Milestone 1)",
    badge_color=GREEN_ACCENT,
    title_size=16, body_size=12, space_before=6
)

add_card(
    s16, Inches(6.8), Inches(1.4), Inches(5.733), Inches(5.35),
    "Milestones 2 & 3: Planned Backend & AI",
    [
        ("PostgreSQL Database Integration", "Prisma ORM migrations, relational indexes, and connection pooling."),
        ("Redis + BullMQ Queue Pipeline", "Asynchronous job workers for SLA countdown and notification dispatch."),
        ("LLM API Zero-Shot Classification", "Automated domain categorization with sub-second deterministic rule fallback."),
        ("Vector Deduplication Engine", "pgvector integration for real-time semantic cosine similarity clustering."),
        ("Multi-Channel Webhook Ingestion", "Datadog, Prometheus, SIEM, and PagerDuty inbound connectors."),
        ("Cryptographic Audit Export", "One-click SOC2 audit report generation with hash-chained logs.")
    ],
    badge="PLANNED ARCHITECTURE",
    badge_color=AMBER_ACCENT,
    title_size=16, body_size=12, space_before=6
)


# ==============================================================================
# SLIDE 17: QUALITY ASSURANCE & TESTING STRATEGY
# ==============================================================================
s17 = prs.slides.add_slide(blank_layout)
set_slide_background(s17)
add_header(s17, "Comprehensive Testing & Quality Assurance Strategy", "Testing Strategy", 17)

tests = [
    ("1. Unit Testing (Jest & React Testing Library)",
     "Validates individual algorithmic modules in isolation:\n• Risk formula boundary tests (P1–P4 threshold boundaries)\n• Zod schema validation for all incident input payloads\n• Regex PII masking accuracy on simulated credentials",
     "Unit QA"),
    ("2. API & Integration Testing (Supertest)",
     "Verifies inter-module contracts and state transitions:\n• REST endpoint status codes and error responses\n• BullMQ asynchronous worker job dispatch and retries\n• PostgreSQL relational integrity via test database transactions",
     "Integration QA"),
    ("3. End-to-End Workflow Testing (Playwright)",
     "Simulates full user journeys in real browser sessions:\n• Incident creation -> Triage -> Squad dispatch -> Resolution\n• Filter, search, and navigation responsiveness\n• Responsive layout validation across desktop, tablet, and mobile",
     "E2E QA"),
    ("4. Alert Storm Simulation & Load Testing",
     "Simulates high-velocity cascade failures:\n• Concurrently ingest 1,000 incident payloads within 5 seconds\n• Measure vector deduplication latency and clustering precision\n• Verify zero dropped events and bounded queue memory",
     "Stress Testing")
]

for idx, (title, desc, badge) in enumerate(tests):
    r_idx = idx // 2
    c_idx = idx % 2
    x = Inches(0.8) + c_idx * Inches(5.95)
    y = Inches(1.4) + r_idx * Inches(2.7)
    
    add_card(
        s17, x, y, Inches(5.75), Inches(2.55),
        title,
        [desc],
        badge=badge,
        badge_color=BLUE_ACCENT,
        title_size=15, body_size=12, space_before=5
    )


# ==============================================================================
# SLIDE 18: PROJECT WORK PLAN & 16-WEEK GANTT SCHEDULE
# ==============================================================================
s18 = prs.slides.add_slide(blank_layout)
set_slide_background(s18)
add_header(s18, "16-Week Engineering Work Plan & Schedule", "Work Plan", 18)

if os.path.exists(IMG_GANTT):
    card_g = s18.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.4), Inches(11.733), Inches(3.6))
    card_g.fill.solid()
    card_g.fill.fore_color.rgb = CARD_BG
    card_g.line.color.rgb = CARD_BORDER
    s18.shapes.add_picture(IMG_GANTT, Inches(1.0), Inches(1.5), width=Inches(11.333))

add_card(
    s18, Inches(0.8), Inches(5.20), Inches(5.7), Inches(1.70),
    "Phases 1 to 4: Foundation to AI Inference",
    [
        "Weeks 1–4: Requirements, UI Prototype (Completed) & PostgreSQL Backend.",
        "Weeks 5–8: Multi-channel Ingestion, PII masking & Hybrid Classifier."
    ],
    badge="Weeks 1–8",
    title_size=14.5, body_size=12, space_before=4
)

add_card(
    s18, Inches(6.8), Inches(5.20), Inches(5.733), Inches(1.70),
    "Phases 5 to 9: Governance to Final Defense",
    [
        "Weeks 9–12: Risk engine, Vector deduplication & SLA escalation.",
        "Weeks 13–16: War rooms, Alert storm benchmark & Final Viva defense."
    ],
    badge="Weeks 9–16",
    badge_color=GREEN_ACCENT,
    title_size=14.5, body_size=12, space_before=4
)


# ==============================================================================
# SLIDE 19: TEAM ROLES & DIVISION OF WORK
# ==============================================================================
s19 = prs.slides.add_slide(blank_layout)
set_slide_background(s19)
add_header(s19, "Student Role Allocation & Division of Work", "Team Roles", 19)

add_card(
    s19, Inches(0.8), Inches(1.4), Inches(5.7), Inches(5.35),
    "Virat Tejas Gowda (USN: 4MH24CA059)",
    [
        ("Role", "Lead Frontend & Architecture Engineer"),
        ("Presentation & State Engine", "Architected Next.js 14 App Router foundation, responsive layout, sidebar, and dashboard metrics."),
        ("Incident Desk & Modal", "Built interactive incident table with multi-criteria filters, search, and Zod client validation."),
        ("Testing & Quality Assurance", "Configured Jest and Playwright testing suites for browser and component validation."),
        ("Technical Documentation", "Authored comprehensive 15-page project synopsis and engineering specifications.")
    ],
    badge="Lead Frontend & QA",
    badge_color=BLUE_ACCENT,
    title_size=16, body_size=12, space_before=6
)

add_card(
    s19, Inches(6.8), Inches(1.4), Inches(5.733), Inches(5.35),
    "Shashi Gowda D (USN: 4MH24CA048)",
    [
        ("Role", "Lead Backend & Data Engineer"),
        ("Database & Schema Modeling", "Designed PostgreSQL relational schema, entity-relationship models, and Prisma ORM migrations."),
        ("Queue & Async Event Bus", "Architected Redis and BullMQ background worker pipeline for SLA countdown and notification jobs."),
        ("AI Triage & Deduplication Pipeline", "Formulated hybrid zero-shot LLM classification and dense vector cosine similarity deduplication."),
        ("Security & Compliance", "Engineered RBAC authorization matrix, AES-256 data security, and SOC2 audit logging.")
    ],
    badge="Lead Backend & Data",
    badge_color=NAVY_PRIMARY,
    title_size=16, body_size=12, space_before=6
)


# ==============================================================================
# SLIDE 20: CONCLUSION, FUTURE SCOPE & ACKNOWLEDGEMENT
# ==============================================================================
s20 = prs.slides.add_slide(blank_layout)
set_slide_background(s20, NAVY_DARK)

box20 = s20.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(0.7), Inches(11.733), Inches(6.1))
box20.fill.solid()
box20.fill.fore_color.rgb = RGBColor(18, 30, 49)
box20.line.color.rgb = RGBColor(30, 58, 95)
box20.line.width = Pt(1.5)

tb20_h = s20.shapes.add_textbox(Inches(1.2), Inches(0.9), Inches(10.9), Inches(0.8))
tf20_h = tb20_h.text_frame
p = tf20_h.paragraphs[0]
r = add_run_text(p, "CONCLUSION & FUTURE RESEARCH HORIZONS")
r.font.name = "Arial"
r.font.size = Pt(24)
r.font.bold = True
r.font.color.rgb = RGBColor(255, 255, 255)

# Left card: Concluding remarks
c_left = s20.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.2), Inches(1.80), Inches(5.3), Inches(3.3))
c_left.fill.solid()
c_left.fill.fore_color.rgb = RGBColor(24, 38, 59)
c_left.line.color.rgb = RGBColor(45, 75, 115)
tf_l = c_left.text_frame
tf_l.word_wrap = True
p = tf_l.paragraphs[0]
r = add_run_text(p, "Concluding Engineering Appraisal\n")
r.font.name = "Arial"
r.font.size = Pt(15)
r.font.bold = True
r.font.color.rgb = RGBColor(147, 197, 253)

p2 = tf_l.add_paragraph()
p2.space_before = Pt(8)
p2.line_spacing = 1.18
r = add_run_text(p2,
    "▪ SANKALP 360 transforms chaotic, reactive incident firefighting into a mathematically governed, cognitive operational science.\n\n"
    "▪ Combines zero-shot LLM triage with sub-second deterministic fallback rules, dense vector duplicate clustering, and active SLA countdowns.\n\n"
    "▪ Successfully delivered Milestone 1 UI prototype proves architectural viability and establishes the foundation for backend completion."
)
r.font.name = "Calibri"
r.font.size = Pt(12)
r.font.color.rgb = RGBColor(226, 232, 240)

# Right card: Future Horizons
c_right = s20.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.80), Inches(5.3), Inches(3.3))
c_right.fill.solid()
c_right.fill.fore_color.rgb = RGBColor(24, 38, 59)
c_right.line.color.rgb = RGBColor(45, 75, 115)
tf_r = c_right.text_frame
tf_r.word_wrap = True
p = tf_r.paragraphs[0]
r = add_run_text(p, "Future Research Horizons\n")
r.font.name = "Arial"
r.font.size = Pt(15)
r.font.bold = True
r.font.color.rgb = RGBColor(147, 197, 253)

p2 = tf_r.add_paragraph()
p2.space_before = Pt(8)
p2.line_spacing = 1.18
r = add_run_text(p2,
    "▪ 1. Federated Multi-Tenant Learning: Train shared incident categorization models without exposing private customer telemetry.\n\n"
    "▪ 2. Autonomous Remediation Orchestration: Link root-cause diagnostics to automated Kubernetes pod rollback & traffic shifting.\n\n"
    "▪ 3. Pre-Mortem Failure Forecasting: Graph neural networks over telemetry metrics to neutralize infrastructure drift before outages occur."
)
r.font.name = "Calibri"
r.font.size = Pt(12)
r.font.color.rgb = RGBColor(226, 232, 240)

# Acknowledgement Banner & Q&A
ack_box = s20.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.2), Inches(5.25), Inches(10.9), Inches(1.3))
ack_box.fill.solid()
ack_box.fill.fore_color.rgb = NAVY_PRIMARY
ack_box.line.color.rgb = BLUE_ACCENT
ack_box.line.width = Pt(1.5)
tf_ack = ack_box.text_frame
tf_ack.vertical_anchor = MSO_ANCHOR.MIDDLE
p_ack = tf_ack.paragraphs[0]
p_ack.alignment = PP_ALIGN.CENTER
r_ack = add_run_text(p_ack, "We express our deepest gratitude to our Project Guide Prof. Nisarga G & Project Coordinator Prof. Nayana N Murthy.\n")
r_ack.font.name = "Arial"
r_ack.font.size = Pt(13)
r_ack.font.bold = True
r_ack.font.color.rgb = RGBColor(255, 255, 255)

p_qa = tf_ack.add_paragraph()
p_qa.alignment = PP_ALIGN.CENTER
r_qa = add_run_text(p_qa, "THANK YOU  |  QUESTIONS & DISCUSSION")
r_qa.font.name = "Arial"
r_qa.font.size = Pt(18)
r_qa.font.bold = True
r_qa.font.color.rgb = RGBColor(52, 211, 153)

# Save PPTX
prs.save(OUTPUT_PPTX)
print(f"Successfully generated PowerPoint Presentation: {OUTPUT_PPTX}")

# Convert PPTX to PDF via PowerPoint COM
print("Converting PPTX to PDF via PowerPoint COM...")
powerpoint = win32com.client.Dispatch("PowerPoint.Application")
try:
    deck = powerpoint.Presentations.Open(OUTPUT_PPTX, WithWindow=False)
    deck.SaveAs(OUTPUT_PDF, 32) # 32 = ppSaveAsPDF
    deck.Close()
    print(f"Successfully converted to PDF Presentation: {OUTPUT_PDF}")
finally:
    powerpoint.Quit()

print("Presentation build complete.")
