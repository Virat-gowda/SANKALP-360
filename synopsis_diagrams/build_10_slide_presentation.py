import os
import pptx
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
import win32com.client
import pymupdf

# ==============================================================================
# COLOR PALETTE DEFINITION (MIT NAVY & CLEAN ENTERPRISE THEME)
# ==============================================================================
NAVY_DARK    = RGBColor(15, 23, 42)     # #0F172A (Deep Charcoal Navy)
NAVY_PRIMARY = RGBColor(27, 54, 93)     # #1B365D (MIT Institutional Navy)
BLUE_ACCENT  = RGBColor(37, 99, 235)    # #2563EB (Vibrant Accent Blue)
BLUE_LIGHT   = RGBColor(239, 246, 255)  # #EFF6FF (Light Blue Tint)
BLUE_BORDER  = RGBColor(191, 219, 254)  # #BFDBFE
SLATE_DARK   = RGBColor(30, 41, 59)     # #1E293B (Primary Text)
SLATE_MUTED  = RGBColor(71, 85, 105)    # #475569 (Secondary Text)
BG_LIGHT     = RGBColor(248, 250, 252)  # #F8FAFC (Slide Canvas)
CARD_BG      = RGBColor(255, 255, 255)  # #FFFFFF (Card Surface)
CARD_BORDER  = RGBColor(226, 232, 240)  # #E2E8F0 (Subtle Border)
GREEN_ACCENT = RGBColor(16, 185, 129)   # #10B981 (Success / Implemented)
AMBER_ACCENT = RGBColor(245, 158, 11)   # #F59E0B (Milestone / Decision)
RED_ACCENT   = RGBColor(220, 38, 38)    # #DC2626 (Risk / Bottleneck)

# Asset Paths
ASSETS_DIR = r"c:\Users\Administrator\OneDrive\Desktop\mini project\synopsis_diagrams"
SCRATCH_DIR = r"C:\Users\Administrator\.gemini\antigravity\brain\51731d2f-06b6-4d14-aa46-36fbc7476684\scratch"

IMG_SEAL = os.path.join(ASSETS_DIR, "media", "image1.png")
IMG_EMBLEM = os.path.join(ASSETS_DIR, "media", "image2.png")
IMG_ARCH = os.path.join(ASSETS_DIR, "architecture_diagram.png")
IMG_FLOWCHART = os.path.join(ASSETS_DIR, "new_flowchart_diagram.png")

OUTPUT_PPTX = r"c:\Users\Administrator\OneDrive\Desktop\mini project\SANKALP_360_Project_Presentation.pptx"
OUTPUT_PDF  = r"c:\Users\Administrator\OneDrive\Desktop\mini project\SANKALP_360_Project_Presentation.pdf"

def add_run_text(paragraph, text=""):
    r = paragraph.add_run()
    if text:
        r.text = text
    return r

def set_slide_background(slide, color=BG_LIGHT):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color

def add_header(slide, title, category="", slide_num=1):
    line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.08))
    line.fill.solid()
    line.fill.fore_color.rgb = BLUE_ACCENT
    line.line.color.rgb = BLUE_ACCENT

    if category:
        badge = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(0.24), Inches(2.6), Inches(0.38))
        badge.fill.solid()
        badge.fill.fore_color.rgb = BLUE_LIGHT
        badge.line.color.rgb = BLUE_ACCENT
        badge.line.width = Pt(1)
        tf_b = badge.text_frame
        tf_b.vertical_anchor = MSO_ANCHOR.MIDDLE
        p_b = tf_b.paragraphs[0]
        p_b.alignment = PP_ALIGN.CENTER
        r_b = add_run_text(p_b, category.upper())
        r_b.font.name = "Arial"
        r_b.font.size = Pt(10)
        r_b.font.bold = True
        r_b.font.color.rgb = BLUE_ACCENT

    tb_t = slide.shapes.add_textbox(Inches(0.8), Inches(0.68), Inches(11.0), Inches(0.60))
    tf_t = tb_t.text_frame
    p_t = tf_t.paragraphs[0]
    r_t = add_run_text(p_t, title)
    r_t.font.name = "Arial"
    r_t.font.size = Pt(25)
    r_t.font.bold = True
    r_t.font.color.rgb = NAVY_DARK

    if os.path.exists(IMG_EMBLEM):
        slide.shapes.add_picture(IMG_EMBLEM, Inches(12.1), Inches(0.22), width=Inches(0.85), height=Inches(0.85))

    b_line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(6.90), Inches(11.733), Inches(0.02))
    b_line.fill.solid()
    b_line.fill.fore_color.rgb = CARD_BORDER
    b_line.line.color.rgb = CARD_BORDER

    tb_fl = slide.shapes.add_textbox(Inches(0.8), Inches(6.92), Inches(8.5), Inches(0.35))
    tf_fl = tb_fl.text_frame
    p_fl = tf_fl.paragraphs[0]
    r_fl = add_run_text(p_fl, "SANKALP 360 | Project Team 21 | Dept. of Artificial Intelligence, MIT Mysore")
    r_fl.font.name = "Calibri"
    r_fl.font.size = Pt(10.5)
    r_fl.font.color.rgb = SLATE_MUTED

    tb_fr = slide.shapes.add_textbox(Inches(11.5), Inches(6.92), Inches(1.0), Inches(0.35))
    tf_fr = tb_fr.text_frame
    p_fr = tf_fr.paragraphs[0]
    p_fr.alignment = PP_ALIGN.RIGHT
    r_fr = add_run_text(p_fr, f"{slide_num} / 10")
    r_fr.font.name = "Calibri"
    r_fr.font.size = Pt(11)
    r_fr.font.bold = True
    r_fr.font.color.rgb = NAVY_PRIMARY

def add_card(slide, left, top, width, height, title, items, badge="", badge_color=BLUE_ACCENT, bg=CARD_BG, title_size=17.5, body_size=13.5, space_before=8, line_spacing=1.20):
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    card.fill.solid()
    card.fill.fore_color.rgb = bg
    card.line.color.rgb = CARD_BORDER
    card.line.width = Pt(1)

    tb = slide.shapes.add_textbox(left + Inches(0.24), top + Inches(0.20), width - Inches(0.48), height - Inches(0.40))
    tf = tb.text_frame
    tf.word_wrap = True

    p0 = tf.paragraphs[0]
    r_t = add_run_text(p0, title)
    r_t.font.name = "Arial"
    r_t.font.size = Pt(title_size)
    r_t.font.bold = True
    r_t.font.color.rgb = NAVY_PRIMARY

    if badge:
        r_b = add_run_text(p0, f"  [{badge}]")
        r_b.font.name = "Arial"
        r_b.font.size = Pt(title_size * 0.68)
        r_b.font.bold = True
        r_b.font.color.rgb = badge_color

    for item in items:
        p = tf.add_paragraph()
        p.space_before = Pt(space_before)
        p.line_spacing = line_spacing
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
# INITIALIZE PRESENTATION (16:9 WIDESCREEN)
# ==============================================================================
prs = pptx.Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.500)
blank_layout = prs.slide_layouts[6]

# ==============================================================================
# SLIDE 1: TITLE SLIDE (PERFECT FIT - ZERO OVERFLOW - V SEMESTER)
# ==============================================================================
s1 = prs.slides.add_slide(blank_layout)
set_slide_background(s1, NAVY_DARK)

# Inner Decorative Frame
box1 = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(0.65), Inches(11.733), Inches(6.20))
box1.fill.solid()
box1.fill.fore_color.rgb = RGBColor(18, 30, 49)
box1.line.color.rgb = RGBColor(30, 58, 95)
box1.line.width = Pt(1.5)

# College Seal (Left)
if os.path.exists(IMG_SEAL):
    s1.shapes.add_picture(IMG_SEAL, Inches(1.3), Inches(0.85), width=Inches(1.15), height=Inches(1.15))

# Department Emblem (Right)
if os.path.exists(IMG_EMBLEM):
    s1.shapes.add_picture(IMG_EMBLEM, Inches(10.8), Inches(0.85), width=Inches(1.15), height=Inches(1.15))

# College & Department Title Box
tb_inst = s1.shapes.add_textbox(Inches(2.6), Inches(0.80), Inches(8.0), Inches(1.25))
tf_inst = tb_inst.text_frame
tf_inst.word_wrap = True

p_inst = tf_inst.paragraphs[0]
p_inst.alignment = PP_ALIGN.CENTER
r = add_run_text(p_inst, "MAHARAJA INSTITUTE OF TECHNOLOGY MYSORE\n")
r.font.name = "Arial"
r.font.size = Pt(18)
r.font.bold = True
r.font.color.rgb = RGBColor(255, 255, 255)

p_dept = tf_inst.add_paragraph()
p_dept.alignment = PP_ALIGN.CENTER
p_dept.space_before = Pt(2)
r = add_run_text(p_dept, "DEPARTMENT OF ARTIFICIAL INTELLIGENCE\n")
r.font.name = "Arial"
r.font.size = Pt(13)
r.font.bold = True
r.font.color.rgb = RGBColor(147, 197, 253)

p_sub = tf_inst.add_paragraph()
p_sub.alignment = PP_ALIGN.CENTER
p_sub.space_before = Pt(2)
r = add_run_text(p_sub, "MINI-PROJECT SYNOPSIS PRESENTATION — ACADEMIC YEAR 2025–2026")
r.font.name = "Calibri"
r.font.size = Pt(10.5)
r.font.bold = True
r.font.color.rgb = RGBColor(203, 213, 225)

# Center Title Hero Banner (top=2.15, height=1.55, ends at 3.70 in)
hero = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.3), Inches(2.15), Inches(10.733), Inches(1.55))
hero.fill.solid()
hero.fill.fore_color.rgb = NAVY_PRIMARY
hero.line.color.rgb = BLUE_ACCENT
hero.line.width = Pt(1.5)
tf_hero = hero.text_frame
tf_hero.vertical_anchor = MSO_ANCHOR.MIDDLE

p_hero1 = tf_hero.paragraphs[0]
p_hero1.alignment = PP_ALIGN.CENTER
r = add_run_text(p_hero1, "SANKALP 360")
r.font.name = "Arial"
r.font.size = Pt(36)
r.font.bold = True
r.font.color.rgb = RGBColor(255, 255, 255)

p_hero2 = tf_hero.add_paragraph()
p_hero2.alignment = PP_ALIGN.CENTER
p_hero2.space_before = Pt(4)
r = add_run_text(p_hero2, "Intelligent Incident, Risk & Response Management Platform")
r.font.name = "Calibri"
r.font.size = Pt(16.5)
r.font.bold = True
r.font.color.rgb = RGBColor(191, 219, 254)

# 3-Column Info Cards (Students, Guide, Coordinator) placed at y=3.95, height=2.65
c_w = Inches(3.4)
c_h = Inches(2.65)
top_cards = Inches(3.95)

# 1. Student Box (vertical_anchor=TOP with internal padding)
c_s = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.2), top_cards, c_w, c_h)
c_s.fill.solid()
c_s.fill.fore_color.rgb = RGBColor(24, 38, 59)
c_s.line.color.rgb = RGBColor(45, 75, 115)
tf_s = c_s.text_frame
tf_s.vertical_anchor = MSO_ANCHOR.TOP
tf_s.margin_top = Inches(0.18)
tf_s.margin_bottom = Inches(0.15)
tf_s.margin_left = Inches(0.20)
tf_s.margin_right = Inches(0.20)

p = tf_s.paragraphs[0]
p.alignment = PP_ALIGN.CENTER
r = add_run_text(p, "STUDENT INVESTIGATORS")
r.font.name = "Arial"
r.font.size = Pt(12.5)
r.font.bold = True
r.font.color.rgb = RGBColor(147, 197, 253)

p2 = tf_s.add_paragraph()
p2.alignment = PP_ALIGN.CENTER
p2.space_before = Pt(8)
r = add_run_text(p2, "1. Virat Tejas Gowda  (4MH24CA059)\n")
r.font.name = "Arial"
r.font.size = Pt(12.5)
r.font.bold = True
r.font.color.rgb = RGBColor(255, 255, 255)

r = add_run_text(p2, "2. Shashi Gowda D  (4MH24CA048)\n\n")
r.font.name = "Arial"
r.font.size = Pt(12.5)
r.font.bold = True
r.font.color.rgb = RGBColor(255, 255, 255)

r = add_run_text(p2, "Project Team No.: 21  |  V Semester")
r.font.name = "Calibri"
r.font.size = Pt(12)
r.font.bold = True
r.font.color.rgb = RGBColor(52, 211, 153)

# 2. Guide Box
c_g = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(4.9), top_cards, c_w, c_h)
c_g.fill.solid()
c_g.fill.fore_color.rgb = RGBColor(24, 38, 59)
c_g.line.color.rgb = RGBColor(45, 75, 115)
tf_g = c_g.text_frame
tf_g.vertical_anchor = MSO_ANCHOR.TOP
tf_g.margin_top = Inches(0.18)
tf_g.margin_bottom = Inches(0.15)
tf_g.margin_left = Inches(0.20)
tf_g.margin_right = Inches(0.20)

p = tf_g.paragraphs[0]
p.alignment = PP_ALIGN.CENTER
r = add_run_text(p, "PROJECT GUIDE")
r.font.name = "Arial"
r.font.size = Pt(12.5)
r.font.bold = True
r.font.color.rgb = RGBColor(147, 197, 253)

p2 = tf_g.add_paragraph()
p2.alignment = PP_ALIGN.CENTER
p2.space_before = Pt(8)
r = add_run_text(p2, "Prof. Nisarga G\n")
r.font.name = "Arial"
r.font.size = Pt(14.5)
r.font.bold = True
r.font.color.rgb = RGBColor(255, 255, 255)
r = add_run_text(p2, "Assistant Professor\nDepartment of Artificial Intelligence\nMaharaja Institute of Technology Mysore")
r.font.name = "Calibri"
r.font.size = Pt(11.5)
r.font.color.rgb = RGBColor(203, 213, 225)

# 3. Coordinator Box
c_c = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8.6), top_cards, c_w, c_h)
c_c.fill.solid()
c_c.fill.fore_color.rgb = RGBColor(24, 38, 59)
c_c.line.color.rgb = RGBColor(45, 75, 115)
tf_c = c_c.text_frame
tf_c.vertical_anchor = MSO_ANCHOR.TOP
tf_c.margin_top = Inches(0.18)
tf_c.margin_bottom = Inches(0.15)
tf_c.margin_left = Inches(0.20)
tf_c.margin_right = Inches(0.20)

p = tf_c.paragraphs[0]
p.alignment = PP_ALIGN.CENTER
r = add_run_text(p, "PROJECT COORDINATOR")
r.font.name = "Arial"
r.font.size = Pt(12.5)
r.font.bold = True
r.font.color.rgb = RGBColor(147, 197, 253)

p2 = tf_c.add_paragraph()
p2.alignment = PP_ALIGN.CENTER
p2.space_before = Pt(8)
r = add_run_text(p2, "Prof. Nayana N Murthy\n")
r.font.name = "Arial"
r.font.size = Pt(14.5)
r.font.bold = True
r.font.color.rgb = RGBColor(255, 255, 255)
r = add_run_text(p2, "Project Coordinator\nDepartment of Artificial Intelligence\nMaharaja Institute of Technology Mysore")
r.font.name = "Calibri"
r.font.size = Pt(11.5)
r.font.color.rgb = RGBColor(203, 213, 225)

# ==============================================================================
# SLIDE 2: BACKGROUND, MOTIVATION & PROBLEM STATEMENT
# ==============================================================================
s2 = prs.slides.add_slide(blank_layout)
set_slide_background(s2)
add_header(s2, "Background, Operational Motivation & Problem Definition", "Problem Statement", 2)

add_card(
    s2, Inches(0.8), Inches(1.38), Inches(5.75), Inches(5.45),
    "Modern Cloud Complexity & Motivation",
    [
        ("Distributed Microservice Sprawl", "Enterprises deploy hundreds of interdependent cloud services, producing millions of noisy telemetry events daily."),
        ("Severe Alert Fatigue", "On-call engineers are inundated by thousands of low-value, duplicate notifications every day, causing cognitive burnout."),
        ("Manual Triage Bottleneck", "Teams spend 60%+ of critical incident downtime manually parsing logs and identifying root causes across unlinked tools."),
        ("High-Velocity Releases", "Continuous CI/CD deployments trigger frequent transient faults and schema configuration drift across multi-cloud clusters."),
        ("The SANKALP 360 Vision", "Converts chaotic, multi-channel alert floods into structured, prioritized, and auditable operational recovery lifecycles.")
    ],
    badge="Industry Context",
    badge_color=BLUE_ACCENT,
    title_size=17.5, body_size=13.0, space_before=8, line_spacing=1.18
)

add_card(
    s2, Inches(6.78), Inches(1.38), Inches(5.75), Inches(5.45),
    "Five Critical Bottlenecks in Existing ITSM",
    [
        ("1. Unfiltered Alert Storm Flooding", "A single upstream microservice failure triggers cascades of hundreds of redundant alerts, paralyzing human responders."),
        ("2. Subjective & Misdirected Triage", "Tickets are routed based on subjective dispatcher interpretations, causing 25–40% misdirected squad assignments."),
        ("3. Redundant Duplicate Ticket Creation", "Multiple users and monitors submit duplicate reports for one outage, causing parallel investigations and wasted hours."),
        ("4. Passive SLA Tracking & Breaches", "Commercial platforms monitor SLAs retrospectively, lacking predictive breach warnings and active escalation countdowns."),
        ("5. Fragmented Compliance Silos", "Investigation notes and remediation timelines are scattered across Slack, Jira, and email, failing SOC2 audits.")
    ],
    badge="Critical Vulnerabilities",
    badge_color=RED_ACCENT,
    title_size=17.5, body_size=13.0, space_before=8, line_spacing=1.18
)

# ==============================================================================
# SLIDE 3: LITERATURE SURVEY & BASE PAPER ANCHOR
# ==============================================================================
s3 = prs.slides.add_slide(blank_layout)
set_slide_background(s3)
add_header(s3, "Literature Survey & Base Paper: CampusIssueMiner (IEEE 2025)", "Literature Survey", 3)

add_card(
    s3, Inches(0.8), Inches(1.38), Inches(11.733), Inches(1.95),
    "Base Paper Bibliographic Record & Core Finding",
    [
        ("Paper Title", "CampusIssueMiner: Privacy-Preserving Triage of Code-Mixed Campus Grievances"),
        ("Authors & Venue", "T. Mohanraj and Visvasa Raja S. — IEEE ICECMSN 2025  |  DOI: 10.1109/ICECMSN68058.2025.11383400"),
        ("Core Contribution", "Demonstrated that automated intake PII sanitization (names, phone numbers, locations) combined with neural sequence classification handles noisy, informal natural language without compromising privacy or triage accuracy.")
    ],
    badge="Base Paper Anchor",
    badge_color=BLUE_ACCENT,
    title_size=17, body_size=13.5, space_before=6, line_spacing=1.18
)

add_card(
    s3, Inches(0.8), Inches(3.48), Inches(5.75), Inches(3.38),
    "What SANKALP 360 Adopts",
    [
        ("Operational Signal Normalization", "Enterprise incident descriptions mirror informal text, mixing stack traces, technical jargon, and service acronyms."),
        ("Intake Credential Masking", "Adopts CampusIssueMiner's privacy philosophy to scrub API keys, tokens, and credentials before text hits LLM workers."),
        ("Automated Routing Paradigm", "Validates our foundational thesis that automated semantic triage is vastly superior to manual dispatcher interpretation.")
    ],
    badge="Conceptual Adoption",
    badge_color=GREEN_ACCENT,
    title_size=16.5, body_size=13.0, space_before=6, line_spacing=1.18
)

add_card(
    s3, Inches(6.78), Inches(3.48), Inches(5.75), Inches(3.38),
    "Critical Research Gaps Beyond Base Paper",
    [
        ("Sub-Second Deterministic Failover", "Campus systems tolerate multi-day batch delays; enterprise cloud outages mandate deterministic rule fallback (<50ms)."),
        ("Dense Vector Duplicate Suppression", "Campus portals treat reports independently; cloud outages generate massive alert storms requiring cosine deduplication (θ ≥ 0.85)."),
        ("Dynamic Blast-Radius SLAs", "Adds multi-factor mathematical risk scoring (R) and automated workload-aware on-call squad dispatch.")
    ],
    badge="Identified Research Gaps",
    badge_color=AMBER_ACCENT,
    title_size=16.5, body_size=13.0, space_before=6, line_spacing=1.18
)

# ==============================================================================
# SLIDE 4: PROJECT AIM & SPECIFIC SMART OBJECTIVES
# ==============================================================================
s4 = prs.slides.add_slide(blank_layout)
set_slide_background(s4)
add_header(s4, "Project Aim & Specific Technical Objectives", "Objectives", 4)

add_card(
    s4, Inches(0.8), Inches(1.38), Inches(11.733), Inches(1.30),
    "Primary Engineering Aim",
    [
        "To architect, build, and evaluate SANKALP 360 — an intelligent, high-performance incident and risk management platform that automates the complete operational lifecycle from multi-channel ingestion to compliance post-mortem."
    ],
    badge="Core Aim",
    badge_color=BLUE_ACCENT,
    title_size=17, body_size=14.0, space_before=4
)

objs = [
    ("Obj 1: Multi-Channel Gateway", "Asynchronous ingestion supporting REST API, Webhooks, and UI with automated PII masking."),
    ("Obj 2: Cognitive Hybrid Classifier", "Zero-shot LLM triage combined with deterministic rule fallbacks across six operational domains."),
    ("Obj 3: Dynamic Multi-Factor Risk", "Mathematically formulate risk scores (blast radius, customer exposure) to compute SLA deadlines."),
    ("Obj 4: Dense Vector Deduplication", "Implement semantic embedding cosine similarity (≥ 0.85) to cluster cascaded outage alerts."),
    ("Obj 5: Workload-Aware Dispatching", "Automated ticket routing factoring on-call rotational rosters, backup leads, and squad capacity."),
    ("Obj 6: SLA Governance & Audit", "Active countdown timers, multi-tier escalation ladders, and SOC2-ready cryptographic audit trails.")
]

for idx, (title, desc) in enumerate(objs):
    r_idx = idx // 3
    c_idx = idx % 3
    x = Inches(0.8) + c_idx * Inches(3.95)
    y = Inches(2.85) + r_idx * Inches(2.0)
    
    add_card(
        s4, x, y, Inches(3.8), Inches(1.90),
        title,
        [desc],
        badge=f"SMART {idx+1}",
        badge_color=GREEN_ACCENT,
        title_size=15, body_size=13, space_before=5
    )

# ==============================================================================
# SLIDE 5: PROPOSED SYSTEM WORKFLOW (THE NEW INTUITIVE FLOWCHART!)
# ==============================================================================
s5 = prs.slides.add_slide(blank_layout)
set_slide_background(s5)
add_header(s5, "Proposed System Workflow & Incident Dataflow", "Workflow", 5)

if os.path.exists(IMG_FLOWCHART):
    s5.shapes.add_picture(IMG_FLOWCHART, Inches(0.8), Inches(1.36), width=Inches(11.733), height=Inches(5.15))

pill_wf = s5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(6.54), Inches(11.733), Inches(0.36))
pill_wf.fill.solid()
pill_wf.fill.fore_color.rgb = CARD_BG
pill_wf.line.color.rgb = BLUE_ACCENT
pill_wf.line.width = Pt(1)
tf_pw = pill_wf.text_frame
tf_pw.vertical_anchor = MSO_ANCHOR.MIDDLE
p_pw = tf_pw.paragraphs[0]
p_pw.alignment = PP_ALIGN.CENTER
r_pw = add_run_text(p_pw, "Key Decision Logic: Alert floods with Cosine Similarity ≥ 0.85 are suppressed & linked to parent root cause; unique incidents bind dynamic SLAs & dispatch.")
r_pw.font.name = "Calibri"
r_pw.font.size = Pt(11)
r_pw.font.bold = True
r_pw.font.color.rgb = NAVY_PRIMARY

# ==============================================================================
# ==============================================================================
# SLIDE 6: 7-TIER SYSTEM ARCHITECTURE BLUEPRINT (EXACT REFERENCE DESIGN)
# ==============================================================================
s6 = prs.slides.add_slide(blank_layout)
set_slide_background(s6)
add_header(s6, "Decoupled 7-Tier System Architecture Blueprint", "Architecture", 6)

IMG_ARCH = os.path.join(ASSETS_DIR, "architecture_diagram.png")
if not os.path.exists(IMG_ARCH):
    IMG_ARCH = os.path.join(scratch_dir, "architecture_diagram.png")

if os.path.exists(IMG_ARCH):
    # Centered prominently at max presentation height (aspect ratio ~1.54:1)
    s6.shapes.add_picture(IMG_ARCH, Inches(2.69), Inches(1.30), width=Inches(7.95), height=Inches(5.15))

pill_arch = s6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(6.52), Inches(11.733), Inches(0.36))
pill_arch.fill.solid()
pill_arch.fill.fore_color.rgb = CARD_BG
pill_arch.line.color.rgb = BLUE_ACCENT
pill_arch.line.width = Pt(1)
tf_pa = pill_arch.text_frame
tf_pa.vertical_anchor = MSO_ANCHOR.MIDDLE
p_pa = tf_pa.paragraphs[0]
p_pa.alignment = PP_ALIGN.CENTER
r_pa = add_run_text(p_pa, "Architectural Blueprint: Decoupled 7-tier pipeline guarantees structured ingestion, dual-stage validation, asynchronous Groq VLM inference, and responsive presentation.")
r_pa.font.name = "Calibri"
r_pa.font.size = Pt(11)
r_pa.font.bold = True
r_pa.font.color.rgb = NAVY_PRIMARY

# ==============================================================================
# SLIDE 7: MATHEMATICAL & ALGORITHMIC FORMULATIONS
# ==============================================================================
s7 = prs.slides.add_slide(blank_layout)
set_slide_background(s7)
add_header(s7, "Mathematical & Algorithmic Formulations", "Methodology", 7)

card_r1 = s7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.38), Inches(5.75), Inches(5.45))
card_r1.fill.solid()
card_r1.fill.fore_color.rgb = CARD_BG
card_r1.line.color.rgb = CARD_BORDER
card_r1.line.width = Pt(1)

tb_r1 = s7.shapes.add_textbox(Inches(1.02), Inches(1.55), Inches(5.30), Inches(5.15))
tf_r1 = tb_r1.text_frame
tf_r1.word_wrap = True

p = tf_r1.paragraphs[0]
r = add_run_text(p, "1. Multi-Factor Risk Formulation")
r.font.name = "Arial"
r.font.size = Pt(18)
r.font.bold = True
r.font.color.rgb = NAVY_PRIMARY
r_b = add_run_text(p, "  [Risk Formula]")
r_b.font.name = "Arial"
r_b.font.size = Pt(12)
r_b.font.bold = True
r_b.font.color.rgb = BLUE_ACCENT

p_f = tf_r1.add_paragraph()
p_f.space_before = Pt(8)
r_f = add_run_text(p_f, "Mathematical Formula: R = 0.35·S + 0.30·I + 0.20·T + 0.15·E")
r_f.font.name = "Consolas"
r_f.font.size = Pt(13.5)
r_f.font.bold = True
r_f.font.color.rgb = BLUE_ACCENT

params_risk = [
    ("S (Base Severity)", "Critical = 4, High = 3, Medium = 2, Low = 1"),
    ("I (Customer Impact)", "Global = 4, Multi-Tenant = 3, Single Tenant = 2, Internal = 1"),
    ("T (Service Tier)", "Tier-0 (Core API) = 4, Tier-1 = 3, Tier-2 = 2, Tier-3 = 1"),
    ("E (Environment)", "Production = 4, Staging = 2, Development = 1")
]

for label, desc in params_risk:
    p = tf_r1.add_paragraph()
    p.space_before = Pt(8)
    p.line_spacing = 1.18
    r_bullet = add_run_text(p, "▪ ")
    r_bullet.font.name = "Arial"
    r_bullet.font.size = Pt(13.5)
    r_bullet.font.bold = True
    r_bullet.font.color.rgb = BLUE_ACCENT
    
    r_lbl = add_run_text(p, label + ": ")
    r_lbl.font.name = "Calibri"
    r_lbl.font.size = Pt(14)
    r_lbl.font.bold = True
    r_lbl.font.color.rgb = SLATE_DARK
    
    r_txt = add_run_text(p, desc)
    r_txt.font.name = "Calibri"
    r_txt.font.size = Pt(13.5)
    r_txt.font.color.rgb = SLATE_MUTED

p_sla_h = tf_r1.add_paragraph()
p_sla_h.space_before = Pt(10)
r_sh = add_run_text(p_sla_h, "▪ Dynamic SLA Mitigation Deadlines:")
r_sh.font.name = "Calibri"
r_sh.font.size = Pt(14)
r_sh.font.bold = True
r_sh.font.color.rgb = NAVY_PRIMARY

p_sla_b = tf_r1.add_paragraph()
p_sla_b.space_before = Pt(4)
p_sla_b.line_spacing = 1.20
r_sb = add_run_text(p_sla_b, "  P1 (R ≥ 3.5): 15m Response, 1h Resolution   |   P2 (2.5–3.4): 30m Response, 4h Resolution\n  P3 (1.5–2.4): 2h Response, 8h Resolution     |   P4 (R < 1.5): 4h Response, 24h Resolution")
r_sb.font.name = "Consolas"
r_sb.font.size = Pt(11.5)
r_sb.font.bold = True
r_sb.font.color.rgb = NAVY_PRIMARY

# Right Card: Deduplication & Fallback
card_r2 = s7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.78), Inches(1.38), Inches(5.75), Inches(5.45))
card_r2.fill.solid()
card_r2.fill.fore_color.rgb = CARD_BG
card_r2.line.color.rgb = CARD_BORDER
card_r2.line.width = Pt(1)

tb_r2 = s7.shapes.add_textbox(Inches(7.00), Inches(1.55), Inches(5.30), Inches(5.15))
tf_r2 = tb_r2.text_frame
tf_r2.word_wrap = True

p = tf_r2.paragraphs[0]
r = add_run_text(p, "2. Dense Vector Deduplication & Fallback")
r.font.name = "Arial"
r.font.size = Pt(18)
r.font.bold = True
r.font.color.rgb = NAVY_PRIMARY
r_b = add_run_text(p, "  [Algorithms]")
r_b.font.name = "Arial"
r_b.font.size = Pt(12)
r_b.font.bold = True
r_b.font.color.rgb = BLUE_ACCENT

p_f2 = tf_r2.add_paragraph()
p_f2.space_before = Pt(8)
r_f2 = add_run_text(p_f2, "Cosine Metric: CosineSim(va, vb) = (va · vb) / (||va||₂ · ||vb||₂) ≥ 0.85")
r_f2.font.name = "Consolas"
r_f2.font.size = Pt(13)
r_f2.font.bold = True
r_f2.font.color.rgb = BLUE_ACCENT

alg_mechanics = [
    ("Clustering Threshold (θ ≥ 0.85)", "Incoming incident embeddings are evaluated against active tickets; scores ≥ 0.85 trigger duplicate suppression."),
    ("Parent-Child Linking", "Symptom alerts link directly to the primary root-cause incident without opening redundant tickets, expanding blast radius topology."),
    ("Workload Balancing Formula", "Automated ticket dispatch assigns to the qualified squad responder minimizing active load: Ws = ∑ w(Pj)."),
    ("Deterministic Rule Failover", "If LLM API latency exceeds 1,500ms or 5xx outages occur, triage instantly falls back to regex / keyword heuristic dictionary.")
]

for label, desc in alg_mechanics:
    p = tf_r2.add_paragraph()
    p.space_before = Pt(10)
    p.line_spacing = 1.20
    r_bullet = add_run_text(p, "▪ ")
    r_bullet.font.name = "Arial"
    r_bullet.font.size = Pt(13.5)
    r_bullet.font.bold = True
    r_bullet.font.color.rgb = BLUE_ACCENT
    
    r_lbl = add_run_text(p, label + ": ")
    r_lbl.font.name = "Calibri"
    r_lbl.font.size = Pt(14)
    r_lbl.font.bold = True
    r_lbl.font.color.rgb = SLATE_DARK
    
    r_txt = add_run_text(p, desc)
    r_txt.font.name = "Calibri"
    r_txt.font.size = Pt(13.5)
    r_txt.font.color.rgb = SLATE_MUTED

# ==============================================================================
# SLIDE 8: IMPLEMENTATION STATUS (MILESTONE 1 VS ROADMAP)
# ==============================================================================
s8 = prs.slides.add_slide(blank_layout)
set_slide_background(s8)
add_header(s8, "Implementation Status: Milestone 1 Delivered vs. Roadmap", "Project Status", 8)

add_card(
    s8, Inches(0.8), Inches(1.38), Inches(5.75), Inches(5.45),
    "Milestone 1: Implemented Foundation",
    [
        ("Enterprise Application Shell", "Next.js 14 App Router + Tailwind CSS with responsive sidebar, header, and search navigation."),
        ("Real-Time KPI Dashboard", "Summary cards for Open, Critical, Overdue incidents and SLA compliance percentage."),
        ("Interactive Incident Desk", "Filterable table with multi-criteria search, category filters, and priority badges."),
        ("Validated New Incident Modal", "Client-side Zod validation preventing empty or malformed submissions with instant state updates."),
        ("Fictional Enterprise Dataset", "Clearly labeled demo incidents across database, network, security, and app domains."),
        ("Zero Fake Integrations", "No claimed active database or fake AI; pure verified client-state prototype with zero build errors.")
    ],
    badge="COMPLETED (Milestone 1)",
    badge_color=GREEN_ACCENT,
    title_size=17.5, body_size=13.0, space_before=8, line_spacing=1.18
)

add_card(
    s8, Inches(6.78), Inches(1.38), Inches(5.75), Inches(5.45),
    "Milestones 2 & 3: Planned Backend & AI",
    [
        ("PostgreSQL Database Integration", "Prisma ORM migrations, relational indexes, and connection pooling for multi-tenant data."),
        ("Redis + BullMQ Queue Pipeline", "Asynchronous job workers for SLA countdown clocks and multi-tier notification dispatch."),
        ("LLM API Zero-Shot Classification", "Automated domain categorization with sub-second deterministic rule fallback."),
        ("Vector Deduplication Engine", "pgvector integration for real-time semantic cosine similarity clustering (θ ≥ 0.85)."),
        ("Multi-Channel Webhook Ingestion", "Automated inbound connectors for Datadog, Prometheus, SIEM, and PagerDuty."),
        ("Cryptographic Audit Export", "One-click SOC2 audit report generation with tamper-evident, hash-chained log verification.")
    ],
    badge="PLANNED ARCHITECTURE",
    badge_color=BLUE_ACCENT,
    title_size=17.5, body_size=13.0, space_before=8, line_spacing=1.18
)

# ==============================================================================
# SLIDE 9: 16-WEEK WORK PLAN & TEAM ALLOCATION
# ==============================================================================
s9 = prs.slides.add_slide(blank_layout)
set_slide_background(s9)
add_header(s9, "16-Week Engineering Work Plan & Team Allocation", "Work Plan", 9)

add_card(
    s9, Inches(0.8), Inches(1.38), Inches(11.733), Inches(1.85),
    "16-Week Engineering Timeline & Work Breakdown",
    [
        ("Weeks 1–4 (Foundations)", "Problem definition, literature survey, requirements specification, and PostgreSQL schema architecture."),
        ("Weeks 5–8 (Ingestion & AI)", "Milestone 1 UI prototype, multi-channel ingestion gateway, zero-shot LLM classification & regex rule fallback."),
        ("Weeks 9–12 (SLA & Queue)", "Redis-backed SLA countdown timers, BullMQ queue, vector deduplication & on-call squad dispatch."),
        ("Weeks 13–16 (Testing & Defense)", "Unit testing (Jest), Playwright E2E testing, security review, final documentation & project defense.")
    ],
    badge="16-Week Gantt Roadmap",
    badge_color=BLUE_ACCENT,
    title_size=16.5, body_size=12.5, space_before=5, line_spacing=1.18
)

add_card(
    s9, Inches(0.8), Inches(3.38), Inches(5.75), Inches(3.45),
    "Virat Tejas Gowda (4MH24CA059)",
    [
        ("Lead Role", "Lead Frontend & Architecture Engineer"),
        ("Presentation & State Engine", "Architected Next.js 14 App Router foundation, responsive layout, sidebar, and dashboard KPI state."),
        ("Incident Desk & Modal", "Built interactive incident table with multi-criteria filters, search, and client-side Zod validation."),
        ("Testing & Documentation", "Configured Jest and Playwright testing suites for browser and component validation; authored 15-page synopsis.")
    ],
    badge="Frontend Lead",
    badge_color=BLUE_ACCENT,
    title_size=16.0, body_size=12.5, space_before=7, line_spacing=1.18
)

add_card(
    s9, Inches(6.78), Inches(3.38), Inches(5.75), Inches(3.45),
    "Shashi Gowda D (4MH24CA048)",
    [
        ("Lead Role", "Lead Backend & Data Engineer"),
        ("Database & Schema Modeling", "Designed PostgreSQL relational schema, entity-relationship models, and Prisma ORM migrations."),
        ("Queue & Async Event Bus", "Architected Redis and BullMQ background worker pipeline for SLA countdown and notification jobs."),
        ("AI Triage & Security", "Formulated hybrid zero-shot LLM classification, pgvector deduplication, RBAC security, and cryptographic audit logging.")
    ],
    badge="Backend Lead",
    badge_color=GREEN_ACCENT,
    title_size=16.0, body_size=12.5, space_before=7, line_spacing=1.18
)

# ==============================================================================
# SLIDE 10: CONCLUSION, FUTURE HORIZONS & ACKNOWLEDGEMENT
# ==============================================================================
s10 = prs.slides.add_slide(blank_layout)
set_slide_background(s10, NAVY_DARK)

box10 = s10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(0.7), Inches(11.733), Inches(6.1))
box10.fill.solid()
box10.fill.fore_color.rgb = RGBColor(18, 30, 49)
box10.line.color.rgb = RGBColor(30, 58, 95)
box10.line.width = Pt(1.5)

tb10_h = s10.shapes.add_textbox(Inches(1.2), Inches(0.85), Inches(10.9), Inches(0.6))
tf10_h = tb10_h.text_frame
p = tf10_h.paragraphs[0]
r = add_run_text(p, "CONCLUSION & FUTURE RESEARCH HORIZONS")
r.font.name = "Arial"
r.font.size = Pt(24)
r.font.bold = True
r.font.color.rgb = RGBColor(255, 255, 255)

c_left = s10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.0), Inches(1.58), Inches(5.7), Inches(3.20))
c_left.fill.solid()
c_left.fill.fore_color.rgb = RGBColor(24, 38, 59)
c_left.line.color.rgb = RGBColor(45, 75, 115)
tf_l = c_left.text_frame
tf_l.word_wrap = True
p = tf_l.paragraphs[0]
r = add_run_text(p, "Concluding Engineering Appraisal")
r.font.name = "Arial"
r.font.size = Pt(16)
r.font.bold = True
r.font.color.rgb = RGBColor(147, 197, 253)

bullets_l = [
    "SANKALP 360 transforms chaotic, reactive incident firefighting into a mathematically governed, cognitive operational science.",
    "Combines zero-shot LLM triage with sub-second deterministic fallback rules, dense vector clustering, and active SLAs.",
    "Successfully delivered Milestone 1 UI prototype proves architectural viability and establishes the foundation for backend completion."
]
for b in bullets_l:
    p = tf_l.add_paragraph()
    p.space_before = Pt(6)
    p.line_spacing = 1.15
    r = add_run_text(p, "▪ " + b)
    r.font.name = "Calibri"
    r.font.size = Pt(12.5)
    r.font.color.rgb = RGBColor(226, 232, 240)

c_right = s10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.833), Inches(1.58), Inches(5.7), Inches(3.20))
c_right.fill.solid()
c_right.fill.fore_color.rgb = RGBColor(24, 38, 59)
c_right.line.color.rgb = RGBColor(45, 75, 115)
tf_r = c_right.text_frame
tf_r.word_wrap = True
p = tf_r.paragraphs[0]
r = add_run_text(p, "Future Research Horizons")
r.font.name = "Arial"
r.font.size = Pt(16)
r.font.bold = True
r.font.color.rgb = RGBColor(147, 197, 253)

bullets_r = [
    "1. Federated Multi-Tenant Learning: Train shared categorization models without exposing private customer telemetry.",
    "2. Autonomous Remediation: Link root-cause diagnostics to automated Kubernetes pod rollback & traffic shifting.",
    "3. Pre-Mortem Failure Forecasting: Graph neural networks over telemetry metrics to neutralize infrastructure drift before outages occur.",
]
for b in bullets_r:
    p = tf_r.add_paragraph()
    p.space_before = Pt(6)
    p.line_spacing = 1.15
    r = add_run_text(p, "▪ " + b)
    r.font.name = "Calibri"
    r.font.size = Pt(12.5)
    r.font.color.rgb = RGBColor(226, 232, 240)

ack_box = s10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.0), Inches(4.95), Inches(11.533), Inches(1.60))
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
r_ack.font.size = Pt(13.5)
r_ack.font.bold = True
r_ack.font.color.rgb = RGBColor(255, 255, 255)

p_qa = tf_ack.add_paragraph()
p_qa.alignment = PP_ALIGN.CENTER
r_qa = add_run_text(p_qa, "THANK YOU  |  QUESTIONS & DISCUSSION")
r_qa.font.name = "Arial"
r_qa.font.size = Pt(20)
r_qa.font.bold = True
r_qa.font.color.rgb = RGBColor(52, 211, 153)

prs.save(OUTPUT_PPTX)
print(f"Successfully generated 10-slide PowerPoint Presentation: {OUTPUT_PPTX}")

print("Converting PPTX to PDF via PowerPoint COM...")
powerpoint = win32com.client.Dispatch("PowerPoint.Application")
try:
    deck = powerpoint.Presentations.Open(OUTPUT_PPTX, WithWindow=False)
    deck.SaveAs(OUTPUT_PDF, 32)
    deck.Close()
    print(f"Successfully converted to 10-slide PDF Presentation: {OUTPUT_PDF}")
finally:
    powerpoint.Quit()

doc = pymupdf.open(OUTPUT_PDF)
print(f"=== VERIFIED PRESENTATION SLIDE COUNT: {len(doc)} SLIDES ===")
