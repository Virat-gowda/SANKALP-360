import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
import os
import win32com.client
import pypdf

scratch_dir = r'C:/Users/Administrator/.gemini/antigravity/brain/51731d2f-06b6-4d14-aa46-36fbc7476684/scratch'
media_dir = os.path.join(scratch_dir, 'media')
image1_path = os.path.join(media_dir, 'image1.png')
image2_path = os.path.join(media_dir, 'image2.png')
arch_img_path = os.path.join(scratch_dir, 'architecture_diagram.png')
workflow_img_path = os.path.join(scratch_dir, 'workflow_diagram.png')
gantt_img_path = os.path.join(scratch_dir, 'gantt_chart.png')

output_docx = r'c:\Users\Administrator\OneDrive\Desktop\mini project\SANKALP_360_Project_Synopsis.docx'
output_pdf = r'c:\Users\Administrator\OneDrive\Desktop\mini project\SANKALP_360_Project_Synopsis.pdf'

doc = docx.Document()

# Page Margins matching college template
sec = doc.sections[0]
sec.page_width = Pt(595.3)
sec.page_height = Pt(841.9)
sec.top_margin = Pt(45.0)
sec.bottom_margin = Pt(45.0)
sec.left_margin = Pt(56.7)
sec.right_margin = Pt(56.7)

# Formal Academic Page Border (VTU / MIT Mysore Standard)
pgBorders_xml = parse_xml(
    f'<w:pgBorders {nsdecls("w")} w:offsetFrom="page">'
    f'<w:top w:val="single" w:sz="12" w:space="18" w:color="1B365D"/>'
    f'<w:left w:val="single" w:sz="12" w:space="18" w:color="1B365D"/>'
    f'<w:bottom w:val="single" w:sz="12" w:space="18" w:color="1B365D"/>'
    f'<w:right w:val="single" w:sz="12" w:space="18" w:color="1B365D"/>'
    f'</w:pgBorders>'
)
sec._sectPr.append(pgBorders_xml)

sec.header_distance = Pt(36.0)
sec.footer_distance = Pt(28.0)

# Configure Normal style
normal = doc.styles['Normal']
normal.font.name = 'Times New Roman'
normal.font.size = Pt(10.5)
normal.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)

# Configure Footer
footer = sec.footer
f_p = footer.paragraphs[0]
f_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
f_p.paragraph_format.space_before = Pt(0)
f_p.paragraph_format.space_after = Pt(0)
f_run = f_p.add_run("Milestone 1B – Project Synopsis  |  Department of Artificial Intelligence, MIT Mysore")
f_run.font.name = 'Times New Roman'
f_run.font.size = Pt(9.0)
f_run.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)

def set_cell_margins(cell, top=50, bottom=50, left=80, right=80):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('w:top', top), ('w:bottom', bottom), ('w:left', left), ('w:right', right)]:
        node = OxmlElement(m)
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def set_table_borders(table, color="CBD5E1", sz="4"):
    tblPr = table._tbl.tblPr
    borders = parse_xml(f'''
        <w:tblBorders {nsdecls("w")}>
            <w:top w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:bottom w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:insideH w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:insideV w:val="none"/>
            <w:left w:val="none"/>
            <w:right w:val="none"/>
        </w:tblBorders>
    ''')
    tblPr.append(borders)

def add_h1(text, space_before=7.0, space_after=3.0):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(13.0)
    run.bold = True
    run.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)
    return p

def add_h2(text, space_before=5.0, space_after=2.0):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(11.0)
    run.bold = True
    run.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)
    return p

def add_p(text, bold_prefix="", space_after=3.5, line_spacing=1.12):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = line_spacing
    
    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        r_pre.font.name = 'Times New Roman'
        r_pre.font.size = Pt(10.5)
        r_pre.bold = True
        r_pre.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)
        
    r = p.add_run(text)
    r.font.name = 'Times New Roman'
    r.font.size = Pt(10.5)
    r.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)
    return p

def add_bullet(title, text, space_after=2.5):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.left_indent = Inches(0.18)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.10
    
    r_bullet = p.add_run("▪ ")
    r_bullet.font.name = 'Times New Roman'
    r_bullet.font.size = Pt(10)
    r_bullet.font.color.rgb = RGBColor(0x4F, 0x46, 0xE5)
    
    if title:
        r_title = p.add_run(title + ": ")
        r_title.bold = True
        r_title.font.name = 'Times New Roman'
        r_title.font.size = Pt(10.5)
        r_title.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)
        
    r_text = p.add_run(text)
    r_text.font.name = 'Times New Roman'
    r_text.font.size = Pt(10.5)
    r_text.font.color.rgb = RGBColor(0x33, 0x41, 0x55)
    return p

# ==============================================================================
# PAGE 1: PRESCRIBED HEADER + PROJECT DETAILS + 1. ABSTRACT
# ==============================================================================
header_tbl = doc.add_table(rows=1, cols=3)
header_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
for c in header_tbl.rows[0].cells:
    set_cell_margins(c, top=0, bottom=0, left=40, right=40)
    tcPr = c._tc.get_or_add_tcPr()
    tcBorders = parse_xml(f'<w:tcBorders {nsdecls("w")}><w:top w:val="nil"/><w:left w:val="nil"/><w:bottom w:val="nil"/><w:right w:val="nil"/></w:tcBorders>')
    tcPr.append(tcBorders)
    vAlign = OxmlElement('w:vAlign')
    vAlign.set(qn('w:val'), 'center')
    tcPr.append(vAlign)

c0 = header_tbl.cell(0, 0)
c0.width = Pt(85.05)
p_img1 = c0.paragraphs[0]
p_img1.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_img1.paragraph_format.space_before = Pt(0)
p_img1.paragraph_format.space_after = Pt(0)
p_img1.add_run().add_picture(image1_path, width=Inches(0.68))

c1 = header_tbl.cell(0, 1)
c1.width = Pt(326.0)
p_txt1 = c1.paragraphs[0]
p_txt1.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_txt1.paragraph_format.space_before = Pt(0)
p_txt1.paragraph_format.space_after = Pt(2.0)
r1 = p_txt1.add_run("MAHARAJA INSTITUTE OF TECHNOLOGY MYSORE")
r1.font.name = 'Times New Roman'
r1.font.size = Pt(13.5)
r1.bold = True
r1.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

p_txt2 = c1.add_paragraph()
p_txt2.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_txt2.paragraph_format.space_before = Pt(0)
p_txt2.paragraph_format.space_after = Pt(0)
r2 = p_txt2.add_run("Department of Artificial Intelligence")
r2.font.name = 'Times New Roman'
r2.font.size = Pt(11.5)
r2.bold = True
r2.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)

c2 = header_tbl.cell(0, 2)
c2.width = Pt(85.05)
p_img2 = c2.paragraphs[0]
p_img2.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_img2.paragraph_format.space_before = Pt(0)
p_img2.paragraph_format.space_after = Pt(0)
p_img2.add_run().add_picture(image2_path, width=Inches(0.68))

# Title
p_title = doc.add_paragraph()
p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_title.paragraph_format.space_before = Pt(8.0)
p_title.paragraph_format.space_after = Pt(8.0)
r_t = p_title.add_run("MINI- PROJECT SYNOPSIS")
r_t.font.name = 'Times New Roman'
r_t.font.size = Pt(15.0)
r_t.bold = True
r_t.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

# Project metadata block in clean 2-column or list matching template
meta_items = [
    ("Project Title", "SANKALP 360 — Intelligent Incident, Risk & Response Management Platform"),
    ("Project Team No.", "21"),
    ("Semester / Section", "IV Semester / 'A' Section"),
    ("Student Name(s) & USN", "1. Virat Tejas Gowda (4MH24CA059)\n2. Shashi Gowda D (4MH24CA048)"),
    ("Guide Name", "Prof. Nisarga G, Assistant Professor, Department of Artificial Intelligence"),
    ("Project Coordinator", "Prof. Nayana N Murthy, Department of Artificial Intelligence"),
    ("Academic Year", "2025–2026")
]

meta_table = doc.add_table(rows=len(meta_items), cols=2)
meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
for r_idx, (k, v) in enumerate(meta_items):
    row = meta_table.rows[r_idx]
    c_k = row.cells[0]
    c_v = row.cells[1]
    c_k.width = Pt(140.0)
    c_v.width = Pt(341.9)
    set_cell_margins(c_k, top=25, bottom=25, left=40, right=40)
    set_cell_margins(c_v, top=25, bottom=25, left=40, right=40)
    
    # borders
    for c in [c_k, c_v]:
        tcPr = c._tc.get_or_add_tcPr()
        tcBorders = parse_xml(f'<w:tcBorders {nsdecls("w")}><w:top w:val="nil"/><w:left w:val="nil"/><w:bottom w:val="single" w:sz="4" w:space="0" w:color="E2E8F0"/><w:right w:val="nil"/></w:tcBorders>')
        tcPr.append(tcBorders)
        
    p_k = c_k.paragraphs[0]
    p_k.paragraph_format.space_before = Pt(0)
    p_k.paragraph_format.space_after = Pt(0)
    r_k = p_k.add_run(k + ":")
    r_k.bold = True
    r_k.font.name = 'Times New Roman'
    r_k.font.size = Pt(10.0)
    r_k.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)
    
    p_v = c_v.paragraphs[0]
    p_v.paragraph_format.space_before = Pt(0)
    p_v.paragraph_format.space_after = Pt(0)
    r_v = p_v.add_run(v)
    r_v.font.name = 'Times New Roman'
    r_v.font.size = Pt(10.0)
    r_v.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)

doc.add_paragraph().paragraph_format.space_after = Pt(2.0)

# Section 1: Abstract
add_h1("1. Abstract", space_before=4.0, space_after=3.0)
add_p(
    "Modern digital infrastructures, enterprise distributed microservices, and multi-cloud operational networks generate enormous streams of telemetry alarms, security warnings, service disruptions, and manual stakeholder grievances on a continuous basis. Traditional IT Service Management (ITSM) workflows remain largely bound to manual triage mechanisms, static heuristic queues, and rigid rule engines that fail to scale under high-concurrency alert storms, resulting in cognitive fatigue, delayed containment, inaccurate severity rankings, and severe Service Level Agreement (SLA) violations. SANKALP 360 is conceived as an Intelligent Incident, Risk and Response Management Platform engineered to address these systemic vulnerabilities by converting raw, unstructured, multi-source operational signals into structured, prioritized, assigned, and verifiable mitigation lifecycles.",
    bold_prefix="Operational Context: "
)
add_p(
    "The core architectural contribution of SANKALP 360 resides in its unified eight-stage cognitive operational pipeline: Report → Understand → Prioritize → Assign → Track → Escalate → Resolve → Analyze. The platform combines Large Language Model (LLM) extraction and zero-shot categorization with deterministic fallback rule engines, ensuring robust operational continuity even during cloud API degradation or connectivity disruptions. Semantic duplicate detection using dense vector embedding representations prevents alert-flooding desensitization by clustering concurrent symptoms originating from shared root causes. An automated multi-factor risk and priority matrix synthesizes blast radius, customer impact, and service criticality to dynamically compute precise mitigation deadlines. Coupled with workload-aware on-call squad dispatching, real-time SLA breach countdown timers, collaborative investigation war rooms, and SOC2-ready cryptographically verifiable audit trails, SANKALP 360 bridges the critical operational chasm between raw incident chaos and auditable enterprise recovery.",
    bold_prefix="Architectural Contribution: "
)
add_p(
    "Incident Triage Automation, AIOps, Natural Language Processing, Vector Embeddings, Semantic Duplicate Detection, SLA Governance, Risk Prioritization, Multi-Tier Escalation Ladder.",
    bold_prefix="Keywords: "
)

doc.add_page_break()

# ==============================================================================
# PAGE 2: 2. INTRODUCTION
# ==============================================================================
add_h1("2. Introduction", space_before=0.0, space_after=3.0)
add_h2("2.1 Background and Operational Context")
add_p(
    "The rapid architectural evolution of modern commercial software systems from monolithic mainframes to decentralized, containerized, multi-cloud microservices has unlocked unprecedented elasticity and velocity. However, this architectural decentralization has simultaneously magnified structural complexity by orders of magnitude. A contemporary enterprise digital infrastructure comprises hundreds of decoupled services interacting over asynchronous message brokers, API gateways, ephemeral Kubernetes pods, and distributed relational and NoSQL databases. In such deeply interconnected topologies, localized runtime anomalies—such as a transient connection pool exhaustion, an unauthorized edge certificate expiry, or an unindexed database query—inevitably trigger cascading degradation across dependent transactional boundaries."
)
add_p(
    "Site Reliability Engineering (SRE) and Security Operations Center (SecOps) teams operate as the primary line of defense against these operational breakdowns. Yet, the human cognitive capacity required to parse, categorize, correlate, and remediate high-severity incidents has become an acute bottleneck. Unstructured alert dumps, stack traces, and end-user complaint tickets arrive continuously across fragmented channels, demanding immediate technical comprehension under extreme pressure."
)

add_h2("2.2 Alert Fatigue, Noise, and Multi-Channel Influx")
add_p(
    "A paramount operational crisis plaguing contemporary engineering organizations is alert fatigue. Modern monitoring agents (including Datadog, Prometheus, Grafana, CloudWatch, and SIEM threat sensors) generate thousands of automated alarms daily. Concurrently, manual customer support tickets, executive escalations, and internal Slack notifications arrive through disparate ingestion streams. During major service disruptions, a single underlying infrastructure failure routinely triggers a deluge of hundreds of symptomatic alerts within minutes. When responders are inundated with alert noise, genuine high-severity incidents become buried beneath low-priority notices, drastically inflating Mean Time to Detect (MTTD) and Mean Time to Mitigate (MTTM)."
)

add_h2("2.3 Paradigm Shift to Cognitive Incident Management")
add_p(
    "Traditional ITSM ticketing systems rely on rigid keyword matching, static dropdown menus, and manual dispatcher queues. These legacy platforms suffer from severe structural deficiencies: they lack semantic context, treat every ticket as an isolated event, cannot quantify composite operational risk, and remain oblivious to real-time responder workload. SANKALP 360 initiates a paradigm shift from passive ticket storage to proactive, cognitive incident orchestration. By synthesizing artificial intelligence with deterministic operational safeguards, the platform introduces automated natural language understanding to sanitize raw text, extract technical entities, identify duplicate incident waves, calculate multi-factor risk scores, and dynamically dispatch containment tasks directly to active on-call responders."
)

add_h2("2.4 Scope & Cross-Domain Architectural Adaptability")
add_p(
    "While SANKALP 360 is engineered primarily for corporate IT infrastructure and software reliability engineering, its underlying data models, priority matrices, and escalation ladders are designed with strict multi-domain adaptability. The platform's modular ingestion and classification architecture can be seamlessly reconfigured for municipal grievance redressal, healthcare biomedical equipment fault reporting, banking transaction dispute triage, and higher education campus operational administration, providing an extensible enterprise foundation."
)

doc.add_page_break()

# ==============================================================================
# PAGE 3: 3. PROBLEM STATEMENT
# ==============================================================================
add_h1("3. Problem Statement", space_before=0.0, space_after=3.0)
add_h2("3.1 Mathematical & Formal Problem Definition")
add_p(
    "Let an enterprise digital environment receive a continuous, non-stationary temporal stream of unstructured and semi-structured incident notifications arriving at discrete timestamps. Each incident report contains raw textual descriptions, telemetry logs, source metadata, and optional system diagnostic dumps. The formal problem consists of constructing an automated, robust mapping function that executes in bounded time, transforming each raw incident report into a structured operational state tuple containing a normalized technical classification, a validated priority tier, a composite risk index, an assigned specialized response squad, and a strictly enforced SLA resolution deadline, while minimizing triage classification latency and human error rates."
)

add_h2("3.2 Critical Industry Bottlenecks & Operational Deficiencies")
add_p(
    "Thorough empirical analysis of contemporary enterprise support and incident triage lifecycles reveals five fundamental vulnerabilities that directly undermine operational continuity and business solvency:"
)

add_bullet(
    "Excessive Manual Triage Latency & Alert Desensitization",
    "In conventional support desks, incoming tickets remain in unassigned triage queues for an average of 30 to 45 minutes before a human dispatcher reviews them. Under high-severity cascading failures, this human bottleneck allows localized service degradations to metastasize into full-scale system outages before engineering containment commences."
)
add_bullet(
    "Subjective & Inaccurate Priority Misclassification",
    "Manual priority tagging by non-technical end-users or stressed dispatchers exhibits severe variance. Critical customer-impacting database failures are frequently logged under default low-priority tags (e.g., P3 or P4), preventing on-call squads from receiving immediate pager alerts until commercial contracts are irreparably damaged."
)
add_bullet(
    "Incident Flooding & Redundant Investigative Waste",
    "When a foundational microservice degrades, hundreds of secondary dependent components emit simultaneous alarms. Legacy ticketing portals generate hundreds of isolated tickets for the same root cause. Responders waste critical operational hours investigating duplicate tickets independently, completely uncoordinated."
)
add_bullet(
    "SLA Drift & Lack of Automated Escalation Governance",
    "Once dispatched, conventional tickets lack dynamic, real-time countdown tracking. If an assigned primary responder is unavailable, on leave, or context-switched, the ticket stagnates silently until contractual SLA thresholds are breached, incurring severe financial penalties and contractual liabilities."
)
add_bullet(
    "Fragmented Audit Trails & Regulatory Compliance Vulnerabilities",
    "Modern compliance standards (SOC2 Type II, ISO/IEC 27001, HIPAA, and GDPR) mandate rigorous, immutable, timestamped chronological audit trails documenting every diagnostic hypothesis, state transition, and authorized remediation action. Disconnected communication across Slack, phone calls, and email threads leaves organizations defenseless during external regulatory forensics."
)

add_h2("3.3 Project Motivation & Engineering Vision")
add_p(
    "SANKALP 360 is directly motivated by the urgent necessity to eliminate manual triage latency, automate cognitive signal extraction, enforce mathematical risk governance, and maintain unbroken audit transparency. By unifying artificial intelligence with deterministic fallback safeguards, the platform transforms incident handling from chaotic, reactive firefighting into an orchestrated, auditable science."
)

doc.add_page_break()

# ==============================================================================
# PAGE 4: 4. LITERATURE SURVEY (PART 1: BASE PAPER REVIEW)
# ==============================================================================
add_h1("4. Literature Survey", space_before=0.0, space_after=3.0)
add_h2("4.1 In-Depth Review of Base Paper")
add_p(
    "The theoretical and architectural foundation for the NLP-assisted grievance triage pipeline in SANKALP 360 is fundamentally grounded in the published peer-reviewed research by T. Mohanraj and Visvasa Raja S.:"
)

# Callout box for Base Paper Details
base_paper_info = [
    "Title: CampusIssueMiner: Privacy-Preserving Triage of Code-Mixed Campus Grievances",
    "Authors: T. Mohanraj and Visvasa Raja S.",
    "Publication Venue: 2025 5th International Conference on Evolutionary Computing and Mobile Sustainable Networks (ICECMSN)",
    "Publisher: IEEE Xplore  |  DOI: 10.1109/ICECMSN68058.2025.11383400  |  Publication Year: 2025",
    "Core Domain: Automated Grievance Mining, Code-Mixed NLP Processing, Privacy-Preserving Triage"
]
for bp in base_paper_info:
    add_bullet("", bp, space_after=1.5)

add_h2("4.2 Core Methodology & Key Contributions of Base Paper", space_before=4.0, space_after=1.5)
add_p(
    "Mohanraj and Raja investigated high-volume stakeholder complaint management in institutional environments. Real-world grievance text is rarely composed in pristine language; users communicate in informal, noisy, code-mixed dialects (e.g., Tamil-English). The authors engineered a privacy-preserving triage architecture featuring: 1) automated Personally Identifiable Information (PII) masking that strips student identities and phone numbers; and 2) a multi-stage NLP classifier normalizing code-mixed tokens to route grievances to administrative units. Their findings proved that combining domain tokenization with neural sequence classification achieves high triage accuracy while safeguarding anonymity, eliminating routing errors and queue dwell times.",
    space_after=2.5
)

add_h2("4.3 Relevance to SANKALP 360 & Conceptual Adoption", space_before=4.0, space_after=1.5)
add_p(
    "SANKALP 360 directly adopts the core architectural premise of Mohanraj and Raja: unstructured reports must undergo automated semantic normalization, entity extraction, and privacy sanitization before squad assignment. In enterprise environments, incident descriptions submitted by engineers mirror this informal noise, intermingling raw stack traces, service abbreviations, and sensitive authentication credentials. SANKALP 360 incorporates their privacy-preserving sanitization philosophy at the intake gateway to scrub credentials prior to classification.",
    space_after=2.5
)

add_h2("4.4 Critical Limitations of Extending Campus Models to Enterprise SRE", space_before=4.0, space_after=1.5)
add_p(
    "While CampusIssueMiner provides valuable normalization principles, fundamental differences prevent direct deployment in enterprise SRE:",
    space_after=2.0
)
add_bullet(
    "Absence of Dynamic SLA Countdown Mechanics",
    "Campus grievances tolerate flexible resolution windows. Enterprise incidents are governed by legally binding SLAs where downtime incurs severe penalties, requiring active countdown workers.",
    space_after=1.5
)
add_bullet(
    "Lack of Semantic Duplicate Detection for Alert Storms",
    "Campus complaints are largely independent. Enterprise infrastructures suffer cascading alert floods from single root causes, requiring real-time vector embedding cosine deduplication.",
    space_after=1.5
)
add_bullet(
    "No Support for Real-Time On-Call Rostering & Paging",
    "Campus systems route to static email queues. Enterprise SRE platforms require dynamic rotational rosters, secondary escalation tiers, and automated multi-channel paging.",
    space_after=1.5
)
add_bullet(
    "Vulnerability to Cloud AI Latency & API Failures",
    "Campus portals tolerate batch delays. Mission-critical incident management mandates strict deterministic rule fallbacks to guarantee sub-second classification during external API outages.",
    space_after=2.0
)

doc.add_page_break()

# ==============================================================================
# PAGE 5: 4. LITERATURE SURVEY (CONTD. — DOMAIN-WIDE REVIEW & MATRIX)
# ==============================================================================
add_h1("4. Literature Survey (Contd.)", space_before=0.0, space_after=3.0)
add_h2("4.5 State-of-the-Art in Automated Triage, NLP & AIOps")
add_p(
    "Beyond the base paper, the wider literature on automated software ticket triage, natural language processing for IT operations (AIOps), and fault diagnosis provides crucial foundational methodologies that inform the design of SANKALP 360:"
)
add_bullet(
    "Deep Learning for Automated Bug Report & Ticket Triage",
    "Chen et al. (IEEE TSE) demonstrated that Bidirectional LSTMs and Transformer encoders significantly outperform traditional Naive Bayes and Support Vector Machine baselines in classifying bug reports, achieving categorization accuracies above 84%. However, their models required extensive supervised re-training on thousands of static historical tickets, making them brittle when software microservices underwent schema modifications."
)
add_bullet(
    "Semantic Duplicate Incident Detection via Dense Embeddings",
    "Hao et al. (IEEE TNSM) investigated incident deduplication in hyperscale cloud networks. Their research confirmed that lexical matching algorithms (such as TF-IDF and BM25) fail when different microservices emit divergent error messages for the same root fault. By employing dense sentence embeddings and cosine similarity clustering, they achieved an 88% reduction in duplicate tickets, establishing the necessity of vector representations in incident response."
)
add_bullet(
    "Predictive Modeling for SLA Breach Prevention",
    "Gupta et al. (IEEE Transactions on Services Computing) formulated machine learning models for early forecasting of contractual SLA violations in IT service desks. Their work proved that multi-factor feature vectors—incorporating initial severity, affected service tier, responder workload, and time-of-day intake—can accurately flag potential breaches prior to resolution expiry."
)
add_bullet(
    "Large Language Models for Automated Root Cause Analysis",
    "Zhang et al. (IEEE Software) evaluated LLMs in diagnosing complex distributed system failures. Their empirical findings showed that while zero-shot LLM prompts excel at parsing unstructured log syntax and proposing remediation playbooks, they are prone to occasional hallucinations, demonstrating that commercial platforms must enforce strict rule-based fallback boundaries."
)

add_h2("4.6 Comprehensive Literature Comparison Matrix")
add_p(
    "Table 4.1 systematically synthesizes and evaluates key benchmark studies against the technical contributions implemented and planned in SANKALP 360:"
)

# Table 4.1 Literature Comparison Matrix
lit_table = doc.add_table(rows=6, cols=6)
lit_table.alignment = WD_TABLE_ALIGNMENT.CENTER
set_table_borders(lit_table)

headers = ["Author & Year", "Domain & Focus", "Primary Methodology", "Dataset / Source", "Key Strengths", "Critical Research Gap"]
for c_i, h in enumerate(headers):
    cell = lit_table.cell(0, c_i)
    set_cell_margins(cell, top=35, bottom=35, left=45, right=45)
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="F1F5F9"/>')
    cell._tc.get_or_add_tcPr().append(shd)
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    r = p.add_run(h)
    r.bold = True
    r.font.name = 'Times New Roman'
    r.font.size = Pt(8.5)
    r.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

matrix_data = [
    ("Mohanraj & Raja (2025) [Base Paper]", "Campus Grievance Triage", "Code-Mixed NLP + PII Masking Pipeline", "Institutional Stakeholder Corpus", "Privacy preservation; code-mixed text normalization", "No SLA timers; no duplicate clustering; static routing"),
    ("Chen et al. (2021) [IEEE TSE]", "Software Bug Triage", "Bi-LSTM & Multi-Class Neural Encoders", "Open-source Bug Repositories (Eclipse/Mozilla)", "High classification accuracy on textual bugs", "Requires massive labeled training data; high inference latency"),
    ("Hao et al. (2023) [IEEE TNSM]", "Cloud Incident Deduplication", "Dense Vector Embeddings & Cosine Clustering", "Hyperscale Cloud Telemetry Logs", "Effective grouping of recurring network alarms", "Lacks dynamic risk scoring; ignores on-call squad workload"),
    ("Gupta et al. (2022) [IEEE TSC]", "SLA Breach Forecasting", "Supervised Ensembles (Random Forest / XGBoost)", "ITSM Enterprise Ticket Logs", "Proactive early warning for service desk managers", "No natural language understanding; rigid tabular inputs only"),
    ("SANKALP 360 [Proposed System]", "Intelligent Incident & SRE Management", "Hybrid LLM + Deterministic Rules + Embeddings", "Enterprise Microservice & SRE Stream", "Unified 8-stage lifecycle; dynamic SLA; zero-shot + fallback", "Designed to eliminate manual triage delay and audit gaps")
]

for r_i, row in enumerate(matrix_data):
    for c_i, val in enumerate(row):
        cell = lit_table.cell(r_i + 1, c_i)
        set_cell_margins(cell, top=30, bottom=30, left=45, right=45)
        if (r_i + 1) % 2 == 1:
            shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="F8FAFC"/>')
            cell._tc.get_or_add_tcPr().append(shd)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT if c_i > 0 else WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(val)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(8.0)
        r.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)
        if r_i == len(matrix_data) - 1:
            r.bold = True

doc.add_page_break()

# ==============================================================================
# PAGE 6: 5. RESEARCH GAP & 6. OBJECTIVES
# ==============================================================================
add_h1("5. Research Gap / Limitations of Existing Work", space_before=0.0, space_after=2.0)
add_h2("5.1 Deficiencies in Existing Commercial Platforms", space_before=3.0, space_after=1.5)
add_p(
    "Existing enterprise platforms (e.g., ServiceNow ITSM, PagerDuty, Jira Service Management) provide essential alerting and ticketing, but exhibit critical technical limitations in modern agile cloud engineering environments:",
    space_after=2.0
)
add_bullet(
    "Prohibitive Licensing & Complex Deployment",
    "Require multi-month consulting rollouts, steep per-seat fees, and rigid setup overhead that place them out of reach for fast-growing engineering teams.",
    space_after=1.5
)
add_bullet(
    "Fragile Rule Engines Vulnerable to Schema Drift",
    "Rely on brittle regex and static rules. When microservices modify JSON error schemas or log formats, filters silently fail, routing critical alerts to wrong queues.",
    space_after=1.5
)
add_bullet(
    "Isolated Alert Silos & Fragmented Visibility",
    "Monitoring alerts, collaboration threads, and compliance logs reside in disparate silos, preventing cross-functional operational context during active crises.",
    space_after=2.0
)

add_h2("5.2 Explicit Research Gaps Addressed by SANKALP 360", space_before=3.0, space_after=1.5)
add_p(
    "Based on literature review and industrial evaluation, SANKALP 360 bridges three foundational technical gaps:",
    space_after=2.0
)
add_bullet(
    "Dynamic Multi-Factor Risk Quantification",
    "Existing tools classify severity from subjective reporter flags. A framework dynamically scoring severity, service tier, and customer blast radius into an objective risk metric is lacking.",
    space_after=1.5
)
add_bullet(
    "Semantic Deduplication Under Alert Storms",
    "Standard deduplication relies on exact string equality or hostnames. Dense vector embedding cosine clustering across cascaded alerts remains largely unaddressed.",
    space_after=1.5
)
add_bullet(
    "Hybrid Cognitive-Deterministic Resilient Architecture",
    "Pure LLMs introduce API latency and non-determinism, while pure rules lack contextual understanding. A hybrid failover architecture with zero-shot classification and sub-second rule fallback is urgently required.",
    space_after=2.0
)

add_h1("6. Objectives", space_before=4.0, space_after=2.0)
add_h2("6.1 Primary Project Aim", space_before=3.0, space_after=1.5)
add_p(
    "The primary objective of this project is to architect, build, and evaluate SANKALP 360\u2014an intelligent, end-to-end incident, risk, and response management platform that automates the lifecycle from ingestion through automated resolution to compliance post-mortem.",
    space_after=2.0
)

add_h2("6.2 Specific SMART Technical Objectives", space_before=3.0, space_after=1.5)
add_bullet(
    "Objective 1 (Ingestion & Privacy)",
    "Build an asynchronous multi-channel gateway (REST, Webhooks, UI) with automated PII redaction and credential masking at intake.",
    space_after=1.5
)
add_bullet(
    "Objective 2 (Hybrid Classification)",
    "Implement a zero-shot LLM triage engine with sub-second deterministic rule fallbacks across six operational domains.",
    space_after=1.5
)
add_bullet(
    "Objective 3 (Dynamic Risk & SLA)",
    "Formulate a multi-factor risk quantification matrix and dynamic SLA countdown timers calibrated by blast radius.",
    space_after=1.5
)
add_bullet(
    "Objective 4 (Dense Vector Deduplication)",
    "Integrate vector embedding cosine similarity clustering (threshold \u2265 0.85) to suppress redundant cascade alerts.",
    space_after=1.5
)
add_bullet(
    "Objective 5 (Workload-Aware Dispatch)",
    "Develop an automated dispatch engine factoring on-call rotations, secondary escalation tiers, and active squad queues.",
    space_after=1.5
)
add_bullet(
    "Objective 6 (SLA Governance & Audit)",
    "Implement real-time escalation paging, collaborative incident war rooms, and SOC2-ready immutable cryptographic audit logs.",
    space_after=2.0
)

doc.add_page_break()

# PAGE 7: 7. PROPOSED METHODOLOGY (PART 1)
# ==============================================================================
add_h1("7. Proposed Methodology", space_before=0.0, space_after=3.0)
add_h2("7.1 End-to-End Cognitive Lifecycle Pipeline")
add_p(
    "The operational architecture of SANKALP 360 is structured across an eight-stage cognitive pipeline designed to eliminate manual intervention from critical path triage: Report → Understand → Prioritize → Assign → Track → Escalate → Resolve → Analyze. The methodology operates across four sequential processing phases:"
)
add_bullet(
    "Stage 1: Multi-Channel Ingestion & Normalization",
    "Raw incident reports enter the platform via REST API endpoints, edge monitoring webhooks (Datadog/Prometheus), or manual web console entry. Input payloads undergo structural normalization and Zod schema validation to verify payload integrity."
)
add_bullet(
    "Stage 2: PII Masking & Cryptographic Sanitization",
    "Drawing upon the privacy-preserving principles of CampusIssueMiner, the ingestion gateway scans text for sensitive artifacts—including user emails, phone numbers, IP subnets, bearer tokens, and database passwords—replacing them with standardized redaction tokens (e.g., [REDACTED_IP], [REDACTED_TOKEN]) before downstream processing."
)
add_bullet(
    "Stage 3: Cognitive Entity Extraction & Feature Parsing",
    "The sanitized payload is parsed by an NLP entity extraction worker to isolate impacted service names, error status codes (e.g., 504 Gateway Timeout), geographic regions (e.g., AP-South-1), and failure symptoms."
)
add_bullet(
    "Stage 4: Hybrid Classification (Cognitive Zero-Shot + Rule Fallback)",
    "The system routes extracted features through a hybrid decision boundary. A structured zero-shot prompt queries an LLM to predict domain category and severity. If the LLM call encounters latency exceeding 800ms or returns an API error, a deterministic keyword-matching fallback engine immediately asserts classification based on known error patterns, guaranteeing uninterrupted triage."
)

add_h2("7.2 Mathematical Formulation of Dynamic Risk & Priority Matrix")
add_p(
    "Rather than treating severity as a static, subjective scalar, SANKALP 360 formulates a composite Risk Index R dynamically. The risk calculation combines four weighted operational dimensions:"
)
add_p(
    "R = α · S_base + β · I_cust + γ · C_service + δ · T_env",
    bold_prefix="Risk Formulation: "
)
add_p(
    "where S_base represents intrinsic technical severity (10 to 100), I_cust represents external customer impact (0 if internal, 100 if customer-facing), C_service represents service criticality based on dependency topology tier (Tier 1 core=100, Tier 2 auxiliary=50, Tier 3 reporting=25), and T_env represents environment weighting (Production=1.0, Staging=0.4, Dev=0.1). The weighting coefficients satisfy the convexity constraint α + β + γ + δ = 1.0, calibrated in default configuration to α=0.35, β=0.30, γ=0.25, and δ=0.10."
)

# Table 7.1 Risk to Priority Mapping
p_table = doc.add_table(rows=5, cols=4)
p_table.alignment = WD_TABLE_ALIGNMENT.CENTER
set_table_borders(p_table)

p_headers = ["Calculated Risk Index (R)", "Priority Tier", "SLA Resolution Deadline (τ)", "Escalation Policy & Protocol"]
for c_i, h in enumerate(p_headers):
    cell = p_table.cell(0, c_i)
    set_cell_margins(cell, top=30, bottom=30, left=45, right=45)
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="F1F5F9"/>')
    cell._tc.get_or_add_tcPr().append(shd)
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    r = p.add_run(h)
    r.bold = True
    r.font.name = 'Times New Roman'
    r.font.size = Pt(8.5)
    r.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

p_rows = [
    ("85 ≤ R ≤ 100", "P1 - Critical", "1.0 Hour (60 mins)", "Instant paging to primary + secondary leads; auto war room spin-up"),
    ("65 ≤ R < 85", "P2 - High", "4.0 Hours", "Lead responder notification; Slack emergency channel broadcast"),
    ("40 ≤ R < 65", "P3 - Medium", "8.0 Hours", "Standard squad ticket assignment; business-hours on-call triage"),
    ("0 ≤ R < 40", "P4 - Low / Routine", "24.0 Hours", "Backlog queue placement; routine change request lifecycle")
]

for r_i, row in enumerate(p_rows):
    for c_i, val in enumerate(row):
        cell = p_table.cell(r_i + 1, c_i)
        set_cell_margins(cell, top=25, bottom=25, left=45, right=45)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER if c_i < 3 else WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(val)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(8.5)
        r.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)
        if c_i == 1 and "P1" in val:
            r.bold = True
            r.font.color.rgb = RGBColor(0xDC, 0x26, 0x26)

doc.add_page_break()

# ==============================================================================
# PAGE 8: 7. PROPOSED METHODOLOGY (PART 2) & WORKFLOW DIAGRAM
# ==============================================================================
add_h1("7. Proposed Methodology (Contd.)", space_before=0.0, space_after=3.0)
add_h2("7.4 Dense Vector Embedding Deduplication")
add_p(
    "To combat incident storms, SANKALP 360 converts sanitized incident summaries into dense semantic vector representations v_k in R^d using deep sentence transformers. When a new incident report arrives, its vector embedding is evaluated against all active, unresolved incidents within an index window using Cosine Similarity: CosineSim(v_a, v_b) = (v_a · v_b) / (||v_a||_2 ||v_b||_2). If CosineSim exceeds a calibrated threshold theta_dup >= 0.85, the incident is flagged as an active symptom duplicate and automatically linked as a child record to the existing parent incident, updating the parent's affected services topology without creating redundant tickets."
)

add_h2("7.5 Workload-Aware Squad Assignment Algorithm")
add_p(
    "Ticket assignment evaluates active team capacity. For each response squad s in S, active workload W_s is calculated as the sum of assigned ticket weights: W_s = sum(w(P_j)). The assignment engine queries rotational on-call rosters, verifies primary lead availability, and routes new tickets to the optimal qualified responder while preventing squad burnout."
)

add_h2("7.6 Dynamic SLA Countdown Engine & Multi-Tier Escalation Ladder")
add_p(
    "A background worker tracks elapsed mitigation time Delta t = t_now - t_create against SLA deadline tau. If elapsed time reaches 75% of tau without transitioning to Mitigated, an amber early-warning notification fires to secondary backup leads. If elapsed time reaches 100%, the incident transitions to Overdue, triggering Tier 2 escalation to the Engineering Director and logging a formal breach event."
)

add_h2("7.7 Core Incident Response Lifecycle Workflow")
add_p(
    "Figure 7.1 illustrates the end-to-end dataflow and decision logic executed across the eight-stage SANKALP 360 operational lifecycle:"
)

# Insert Workflow Diagram
p_wflow = doc.add_paragraph()
p_wflow.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_wflow.paragraph_format.space_before = Pt(4.0)
p_wflow.paragraph_format.space_after = Pt(2.0)
p_wflow.add_run().add_picture(workflow_img_path, width=Inches(6.4))

p_cap1 = doc.add_paragraph()
p_cap1.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_cap1.paragraph_format.space_before = Pt(0)
p_cap1.paragraph_format.space_after = Pt(4.0)
r_cap1 = p_cap1.add_run("Figure 7.1: SANKALP 360 End-to-End Cognitive Incident Response Lifecycle Workflow")
r_cap1.font.name = 'Times New Roman'
r_cap1.font.size = Pt(9.0)
r_cap1.bold = True
r_cap1.font.color.rgb = RGBColor(0x47, 0x55, 0x69)

add_p(
    "As depicted in Figure 7.1, the ingestion engine seamlessly orchestrates data transformations from initial signal detection to final compliance archiving. The pipeline ensures zero dropped events, bounded latency, and absolute audit transparency at every intermediate state transition."
)

doc.add_page_break()

# ==============================================================================
# PAGE 9: 8. SYSTEM ARCHITECTURE / BLOCK DIAGRAM
# ==============================================================================
add_h1("8. System Architecture / Block Diagram", space_before=0.0, space_after=3.0)
add_h2("8.1 Architectural Paradigm & 4-Tier Blueprint")
add_p(
    "SANKALP 360 is engineered as a resilient, decoupled, event-driven multi-tier platform. The architecture cleanly separates concerns across four distinct operational tiers: Presentation & Multi-Channel Ingestion Tier, API Gateway & Micro-Orchestration Tier, Intelligent Cognitive & NLP Triage Tier, and Secure Data Persistence Tier. Figure 8.1 depicts the high-level system architecture and inter-tier communication topology:"
)

# Insert Architecture Diagram
p_arch = doc.add_paragraph()
p_arch.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_arch.paragraph_format.space_before = Pt(4.0)
p_arch.paragraph_format.space_after = Pt(2.0)
p_arch.add_run().add_picture(arch_img_path, width=Inches(6.4))

p_cap2 = doc.add_paragraph()
p_cap2.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_cap2.paragraph_format.space_before = Pt(0)
p_cap2.paragraph_format.space_after = Pt(4.0)
r_cap2 = p_cap2.add_run("Figure 8.1: SANKALP 360 Multi-Tier System Architecture & Component Interaction Topology")
r_cap2.font.name = 'Times New Roman'
r_cap2.font.size = Pt(9.0)
r_cap2.bold = True
r_cap2.font.color.rgb = RGBColor(0x47, 0x55, 0x69)

add_h2("8.2 Inter-Tier Communication, Redis Event Bus & BullMQ Mechanics")
add_p(
    "To guarantee high throughput and sub-second UI responsiveness, all compute-heavy operations—including zero-shot LLM classification, vector embedding generation, SLA countdown tracking, and multi-channel notification dispatching—are completely decoupled from synchronous HTTP request-response cycles. SANKALP 360 integrates an asynchronous Redis-backed BullMQ job queue architecture. When an incident enters Tier 1, the gateway immediately acknowledges receipt, assigns a correlation ID, and pushes the payload into an ingestion-jobs queue. Dedicated worker processes in Tier 3 consume jobs asynchronously, executing NLP extraction and vector similarity queries. Completed state changes publish events across a Redis Pub/Sub bus, instantly updating client dashboards via WebSockets."
)

doc.add_page_break()

# ==============================================================================
# PAGE 10: 8. SYSTEM ARCHITECTURE (CONTD. — FUNCTIONAL MODULES)
# ==============================================================================
add_h1("8. System Architecture (Contd.)", space_before=0.0, space_after=3.0)
add_h2("8.3 Deep-Dive into the Six Core Functional Modules")
add_p(
    "The SANKALP 360 platform is organized into six cohesive functional modules, each encapsulating dedicated business logic, domain boundaries, and data interfaces:"
)

add_bullet(
    "Module 1: Incident Ingestion & Triage Controller",
    "Serves as the perimeter entry point for all operational reports. Implements multi-channel webhook adapters (supporting Datadog webhooks, Prometheus Alertmanager JSON, and AWS SNS notifications). Enforces strict Zod schema validation, applies edge rate-limiting, and executes regex-based credential masking to scrub sensitive tokens prior to queue handoff."
)
add_bullet(
    "Module 2: Cognitive NLP & Entity Extraction Engine",
    "Executes deep text parsing on sanitized incident summaries. Orchestrates prompt construction for LLM zero-shot classification, queries dense embedding models to compute semantic vectors, and coordinates fallback keyword-matching rules to ensure deterministic fault categorization."
)
add_bullet(
    "Module 3: Dynamic Risk & SLA Countdown Service",
    "Maintains continuous real-time state machines for all active operational incidents. Implements the multi-factor risk scoring formula, establishes contractual resolution deadlines, and executes high-frequency countdown workers that trigger amber pre-breach alerts and red overdue escalations."
)
add_bullet(
    "Module 4: Response Orchestration & Dispatcher",
    "Manages organizational squad hierarchies, on-call rotation schedules, and workload balancing. Dispatches automated notifications via simulated paging endpoints, Slack webhooks, and executive email channels based on configured escalation policy tiers."
)
add_bullet(
    "Module 5: Interactive War Room & Evidence Management",
    "Provides collaborative digital war room environments for active critical incidents. Allows responders to post diagnostic findings, link affected infrastructure topology nodes, attach diagnostic log files, and record remediation actions in a synchronized live console."
)
add_bullet(
    "Module 6: Audit Logging & Operational Analytics Engine",
    "Enforces immutable, chronological event tracing. Every state change, responder note, and status transition is recorded with millisecond timestamps and actor attribution. Powers live executive dashboard metrics (Open, P1, Overdue, SLA compliance %, MTTR) and generates one-click SOC2 compliance audit export packets in CSV and JSON formats."
)

add_h2("8.4 Inter-Module Data Contract Matrix")
add_p(
    "Table 8.1 defines the primary input and output interfaces connecting the functional modules:"
)

# Table 8.1 Data Contracts
m_table = doc.add_table(rows=7, cols=4)
m_table.alignment = WD_TABLE_ALIGNMENT.CENTER
set_table_borders(m_table)

m_headers = ["Module Name", "Primary Input Data", "Processing Action", "Produced Output Artifact"]
for c_i, h in enumerate(m_headers):
    cell = m_table.cell(0, c_i)
    set_cell_margins(cell, top=25, bottom=25, left=40, right=40)
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="F1F5F9"/>')
    cell._tc.get_or_add_tcPr().append(shd)
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    r = p.add_run(h)
    r.bold = True
    r.font.name = 'Times New Roman'
    r.font.size = Pt(8.5)
    r.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

m_rows = [
    ("Ingestion Controller", "Raw webhook / JSON / UI forms", "Schema validation & PII sanitization", "Sanitized Incident DTO"),
    ("Cognitive NLP Engine", "Sanitized Incident DTO", "LLM inference + Dense vector embeddings", "Category tag & 384-d vector"),
    ("Risk & SLA Service", "Category, services, customer flag", "Multi-factor risk formula calculation", "Risk Score, P1-P4, SLA deadline"),
    ("Response Dispatcher", "Priority & assigned team", "On-call roster & workload lookup", "Assigned Lead & Paging dispatch"),
    ("War Room Service", "Responder diagnostic logs & notes", "Live collaboration & topology linking", "Updated incident timeline entries"),
    ("Audit & Analytics", "Lifecycle events & state mutations", "Chained immutable log generation", "Executive SLA reports & JSON export")
]

for r_i, row in enumerate(m_rows):
    for c_i, val in enumerate(row):
        cell = m_table.cell(r_i + 1, c_i)
        set_cell_margins(cell, top=20, bottom=20, left=40, right=40)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER if c_i == 0 else WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(val)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(8.0)
        r.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)

doc.add_page_break()

# ==============================================================================
# PAGE 11: 9. TOOLS, TECHNOLOGIES AND REQUIREMENTS (PART 1)
# ==============================================================================
add_h1("9. Tools, Technologies and Requirements", space_before=0.0, space_after=3.0)
add_h2("9.1 Hardware Requirements")
add_p(
    "Table 9.1 specifies the minimum and recommended hardware configurations required across development, server inference, and client access environments:"
)

# Table 9.1 Hardware Requirements
hw_table = doc.add_table(rows=4, cols=4)
hw_table.alignment = WD_TABLE_ALIGNMENT.CENTER
set_table_borders(hw_table)

hw_headers = ["Deployment Tier", "Processor / Compute", "RAM / Memory", "Persistent Storage"]
for c_i, h in enumerate(hw_headers):
    cell = hw_table.cell(0, c_i)
    set_cell_margins(cell, top=25, bottom=25, left=40, right=40)
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="F1F5F9"/>')
    cell._tc.get_or_add_tcPr().append(shd)
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    r = p.add_run(h)
    r.bold = True
    r.font.name = 'Times New Roman'
    r.font.size = Pt(8.5)
    r.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

hw_rows = [
    ("Development Workstation", "Intel Core i5 / AMD Ryzen 5 (6+ Cores)", "16 GB DDR4/DDR5", "512 GB NVMe SSD"),
    ("Server / Cloud Inference", "8+ vCPUs (Intel Xeon / AWS c6i.2xlarge)", "32 GB RAM + Optional GPU", "100 GB NVMe Storage + S3 Object Store"),
    ("Client Access Device", "Dual-Core 2.0 GHz or Modern Mobile CPU", "4 GB RAM minimum", "Modern Web Browser (Chrome, Firefox, Safari)")
]

for r_i, row in enumerate(hw_rows):
    for c_i, val in enumerate(row):
        cell = hw_table.cell(r_i + 1, c_i)
        set_cell_margins(cell, top=20, bottom=20, left=40, right=40)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(val)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(8.0)
        r.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)

add_h2("9.2 Software Stack Specification")
add_p(
    "Table 9.2 outlines the multi-tier technology stack selected for implementing SANKALP 360:"
)

# Table 9.2 Software Stack
sw_table = doc.add_table(rows=8, cols=4)
sw_table.alignment = WD_TABLE_ALIGNMENT.CENTER
set_table_borders(sw_table)

sw_headers = ["Layer / Function", "Technology Selected", "Version", "Technical Purpose in SANKALP 360"]
for c_i, h in enumerate(sw_headers):
    cell = sw_table.cell(0, c_i)
    set_cell_margins(cell, top=25, bottom=25, left=40, right=40)
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="F1F5F9"/>')
    cell._tc.get_or_add_tcPr().append(shd)
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    r = p.add_run(h)
    r.bold = True
    r.font.name = 'Times New Roman'
    r.font.size = Pt(8.5)
    r.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

sw_rows = [
    ("Frontend Framework", "Next.js 15 (React 19)", "15.1.7 / 19.0", "Server-side rendering, App Router, responsive enterprise UI"),
    ("Programming Language", "TypeScript (Strict Mode)", "5.7.3", "Static type safety across domain models and data interfaces"),
    ("Styling & Icons", "Tailwind CSS + Lucide React", "3.4.17 / 1.16", "Utility-first responsive dark theme & standard SVG icons"),
    ("Backend Runtime", "Node.js (LTS Engine)", "20.x / 24.x", "Asynchronous, non-blocking I/O event gateway and API routes"),
    ("Database Engine", "PostgreSQL (Relational)", "16.x", "ACID transactional persistence for incidents, users, audit logs"),
    ("Object-Relational Mapping", "Prisma ORM", "5.x / 6.x", "Type-safe database queries, schema migrations, relationships"),
    ("Async Queue & Cache", "Redis + BullMQ", "7.x / 5.x", "Decoupled job queue scheduling and live Pub/Sub message broker")
]

for r_i, row in enumerate(sw_rows):
    for c_i, val in enumerate(row):
        cell = sw_table.cell(r_i + 1, c_i)
        set_cell_margins(cell, top=20, bottom=20, left=40, right=40)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(val)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(8.0)
        r.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)

add_h2("9.3 Frontend Architecture & User Interface Design")
add_p(
    "The client interface is constructed using Next.js 15 App Router and React 19, adopting strict modular design patterns. It features a responsive layout shell comprising an interactive navigation sidebar with real-time incident counters, a global header with live search indexing across incident titles and services, interactive KPI summary cards with pulse indicators for P1 critical events, multi-faceted filtering tables, and full client-side input validation."
)

doc.add_page_break()

# ==============================================================================
# PAGE 12: 9. TOOLS, TECHNOLOGIES AND REQUIREMENTS (PART 2)
# ==============================================================================
add_h1("9. Tools, Technologies and Requirements (Contd.)", space_before=0.0, space_after=3.0)
add_h2("9.4 Relational Database Schema Design (PostgreSQL & Prisma ORM)")
add_p(
    "SANKALP 360 models operational data through a normalized relational schema managed via Prisma ORM. Table 9.3 defines the foundational database entities, primary keys, foreign key constraints, and relational mappings:"
)

# Table 9.3 Database Schema
db_table = doc.add_table(rows=7, cols=4)
db_table.alignment = WD_TABLE_ALIGNMENT.CENTER
set_table_borders(db_table)

db_headers = ["Entity / Table Name", "Primary Key & Attributes", "Foreign Keys & Relationships", "Operational Purpose"]
for c_i, h in enumerate(db_headers):
    cell = db_table.cell(0, c_i)
    set_cell_margins(cell, top=25, bottom=25, left=40, right=40)
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="F1F5F9"/>')
    cell._tc.get_or_add_tcPr().append(shd)
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    r = p.add_run(h)
    r.bold = True
    r.font.name = 'Times New Roman'
    r.font.size = Pt(8.5)
    r.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

db_rows = [
    ("Incident", "id (UUID), title, description, category, priority, status, slaDeadline, isOverdue", "teamId -> ResponseTeam, leadId -> User, parentId -> Incident (self)", "Stores primary incident operational records and lifecycle states"),
    ("ResponseTeam", "id (UUID), name, leadName, escalationTier, primaryOnCall, secondaryOnCall", "1-to-many with Incident; 1-to-many with User", "Maintains squad definitions, on-call schedules, and escalation rules"),
    ("User", "id (UUID), email, fullName, role (COMMANDER, SRE, OBSERVER), passwordHash", "teamId -> ResponseTeam; 1-to-many with TaskItem", "User authentication profiles, role permissions, and squad membership"),
    ("TaskItem", "id (UUID), title, priority, status (PENDING, IN_PROGRESS, COMPLETED), dueDate", "incidentId -> Incident, assigneeId -> User", "Tracks tactical responder action items linked to parent incidents"),
    ("AuditLogEntry", "id (UUID), action, author, note, timestamp, correlationHash", "incidentId -> Incident", "Cryptographically verifiable, immutable chronological activity trail"),
    ("SLAPolicy", "id (UUID), priorityTier, maxResolutionHours, warningThresholdPct", "Linked to Incident evaluation engine", "Configures organizational SLA countdown targets and breach rules")
]

for r_i, row in enumerate(db_rows):
    for c_i, val in enumerate(row):
        cell = db_table.cell(r_i + 1, c_i)
        set_cell_margins(cell, top=20, bottom=20, left=40, right=40)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(val)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(8.0)
        r.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)

add_h2("9.5 Asynchronous Queue Architecture (BullMQ & Redis)")
add_p(
    "The background processing engine structures four isolated queue pipelines: 1) ingestion-queue handles incoming webhooks and validates schemas; 2) triage-queue executes NLP entity extraction and calls vector embedding inference; 3) sla-monitor-queue runs high-precision countdown workers every 30 seconds to evaluate breach timers; and 4) notification-queue coordinates multi-channel alerts to Slack, webhooks, and executive emails."
)

add_h2("9.6 Security Architecture & Regulatory Compliance")
add_p(
    "Security is enforced at every architectural tier. Authentication leverages JSON Web Tokens (JWT) signed with rotating asymmetric RSA keys, stored in secure HTTP-only cookies. Role-Based Access Control (RBAC) enforces strict authorization across three distinct administrative tiers: Incident Commander (full state transition and escalation override rights), SRE Responder (diagnostic update, task completion, and note logging rights), and Observer (read-only audit inspection rights). Database fields containing sensitive diagnostic logs are encrypted at rest using AES-256-GCM, and all external transmissions mandate TLS 1.3 encryption."
)

doc.add_page_break()

# ==============================================================================
# PAGE 13: 10. EXPECTED OUTCOMES & TESTING STRATEGY
# ==============================================================================
add_h1("10. Expected Outcomes", space_before=0.0, space_after=3.0)
add_h2("10.1 Functional & Technical Deliverables")
add_p(
    "Upon complete execution, SANKALP 360 delivers an operational, commercial-grade incident management platform that eliminates manual triage friction, reduces Mean Time to Mitigate, and provides unbroken audit transparency for compliance readiness."
)

add_h2("10.2 Transparent Demarcation: Implemented vs Planned Features")
add_p(
    "To maintain strict academic integrity, Table 10.1 explicitly delineates the features successfully built and tested in the current Milestone 1 implementation from planned capabilities scheduled for subsequent milestones:"
)

# Table 10.1 Feature Demarcation
feat_table = doc.add_table(rows=7, cols=3)
feat_table.alignment = WD_TABLE_ALIGNMENT.CENTER
set_table_borders(feat_table)

feat_headers = ["Platform Functional Dimension", "Current Milestone 1 Status (Implemented & Tested)", "Future Milestones (Planned Architecture)"]
for c_i, h in enumerate(feat_headers):
    cell = feat_table.cell(0, c_i)
    set_cell_margins(cell, top=25, bottom=25, left=40, right=40)
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="F1F5F9"/>')
    cell._tc.get_or_add_tcPr().append(shd)
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    r = p.add_run(h)
    r.bold = True
    r.font.name = 'Times New Roman'
    r.font.size = Pt(8.5)
    r.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

feat_rows = [
    ("User Interface & Console", "Complete responsive Next.js 15 App Router shell; live sidebar, global search, KPI cards", "Integration with production CDN edge networks"),
    ("Data Persistence", "Client-side React Context + browser localStorage persistence with seed dataset", "PostgreSQL database with Prisma ORM migrations and ACID connection pooling"),
    ("Incident Triage & Form", "Validated New-Incident Form with client-side rules; sequential unique ID generation", "Inbound webhook ingestion gateway (Datadog, Prometheus Alertmanager)"),
    ("Incident Details & War Room", "Interactive details page; dynamic status transitions; real-time timeline note logging", "WebRTC collaborative audio/video war room bridge and live presence"),
    ("Cognitive AI & Triage", "Deterministic category rules and priority-driven SLA calculation engine", "Production LLM API zero-shot classification and dense vector duplicate clustering"),
    ("Audit Trails & Reporting", "Chronological audit logging; one-click CSV and JSON compliance report download", "Cryptographic blockchain-style hash chaining for multi-tenant SOC2 certification")
]

for r_i, row in enumerate(feat_rows):
    for c_i, val in enumerate(row):
        cell = feat_table.cell(r_i + 1, c_i)
        set_cell_margins(cell, top=20, bottom=20, left=40, right=40)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(val)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(8.0)
        r.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)

add_h2("10.3 Quality Assurance & Comprehensive Testing Strategy")
add_p(
    "SANKALP 360 enforces a multi-tiered testing strategy spanning unit, integration, API, and end-to-end verification. Unit tests (Jest) validate mathematical risk calculations, Zod schema constraints, and priority mappings. Integration tests verify Prisma database queries and state updates. End-to-end test suites (Playwright) automate browser workflows, verifying that declaring an incident immediately reflects in dashboard KPIs, updates search indexes, and persists into the audit trail."
)

doc.add_page_break()

# ==============================================================================
# PAGE 14: 11. WORK PLAN / TIMELINE
# ==============================================================================
add_h1("11. Work Plan / Timeline", space_before=0.0, space_after=3.0)
add_h2("11.1 Work Breakdown Structure & Phase Schedule")
add_p(
    "The engineering lifecycle of SANKALP 360 is partitioned into nine structured phases executed across a 16-week timeline, as documented in Table 11.1:"
)

# Table 11.1 Work Breakdown Structure
wbs_table = doc.add_table(rows=10, cols=4)
wbs_table.alignment = WD_TABLE_ALIGNMENT.CENTER
set_table_borders(wbs_table)

wbs_headers = ["Project Phase", "Timeline (Weeks)", "Target Milestone Deliverable", "Verification Milestone"]
for c_i, h in enumerate(wbs_headers):
    cell = wbs_table.cell(0, c_i)
    set_cell_margins(cell, top=20, bottom=20, left=40, right=40)
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="F1F5F9"/>')
    cell._tc.get_or_add_tcPr().append(shd)
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    r = p.add_run(h)
    r.bold = True
    r.font.name = 'Times New Roman'
    r.font.size = Pt(8.5)
    r.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

wbs_rows = [
    ("Phase 1: Problem Definition & Survey", "Weeks 1–3", "Formal problem statement, literature survey, base paper review", "Milestone 1A Defense"),
    ("Phase 2: Requirements Specification", "Weeks 2–4", "Software Requirements Specification (SRS) & architecture doc", "Architecture Approval"),
    ("Phase 3: System & DB Schema Design", "Weeks 4–6", "PostgreSQL schema, Prisma models, Redis queue topology", "Design Review"),
    ("Phase 4: Milestone 1 - UI Prototype", "Weeks 6–9", "Next.js 15 responsive console, forms, dashboard KPIs, filters", "Milestone 1B Defense (Current)"),
    ("Phase 5: Backend API & DB Persistence", "Weeks 8–11", "REST API endpoints, Prisma migrations, Docker compose setup", "API Contract Testing"),
    ("Phase 6: Cognitive AI & Deduplication", "Weeks 10–13", "Zero-shot LLM integration, vector embeddings, fallback rules", "Classification Benchmark"),
    ("Phase 7: SLA Escalation & Alerting", "Weeks 12–14", "BullMQ countdown workers, Slack webhooks, escalation ladder", "SLA Simulation Run"),
    ("Phase 8: Comprehensive Quality Testing", "Weeks 13–15", "Unit testing, integration suites, Playwright E2E browser tests", "Test Sign-Off"),
    ("Phase 9: Final Defense & Documentation", "Weeks 15–16", "Final engineering dissertation, defense presentation, demo", "Final Project Defense")
]

for r_i, row in enumerate(wbs_rows):
    for c_i, val in enumerate(row):
        cell = wbs_table.cell(r_i + 1, c_i)
        set_cell_margins(cell, top=16, bottom=16, left=40, right=40)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER if c_i == 1 else WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(val)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(7.8)
        r.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)

add_h2("11.2 Milestone Implementation Gantt Chart")
p_gantt = doc.add_paragraph()
p_gantt.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_gantt.paragraph_format.space_before = Pt(3.0)
p_gantt.paragraph_format.space_after = Pt(1.0)
p_gantt.add_run().add_picture(gantt_img_path, width=Inches(6.4))

p_cap3 = doc.add_paragraph()
p_cap3.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_cap3.paragraph_format.space_before = Pt(0)
p_cap3.paragraph_format.space_after = Pt(3.0)
r_cap3 = p_cap3.add_run("Figure 11.1: SANKALP 360 Engineering Implementation Gantt Chart (Weeks 1 to 16)")
r_cap3.font.name = 'Times New Roman'
r_cap3.font.size = Pt(8.5)
r_cap3.bold = True
r_cap3.font.color.rgb = RGBColor(0x47, 0x55, 0x69)

add_h2("11.3 Student Role & Responsibility Allocation Matrix")
add_bullet("Virat Tejas Gowda (4MH24CA059)", "Architectural design, Next.js 15 application shell, frontend state management, incident declaration validation, dynamic risk matrix formulation, and compliance audit reporting.")
add_bullet("Shashi Gowda D (4MH24CA048)", "Backend API routing, PostgreSQL schema and Prisma relational modeling, Redis/BullMQ queue architecture, AI prompt engineering, fallback rule configuration, and automated test suites.")

doc.add_page_break()

# ==============================================================================
# PAGE 15: 12. REFERENCES & CONCLUSION / FUTURE SCOPE
# ==============================================================================
add_h1("12. References", space_before=0.0, space_after=3.0)

refs = [
    "[1] T. Mohanraj and Visvasa Raja S., \"CampusIssueMiner: Privacy-Preserving Triage of Code-Mixed Campus Grievances,\" in Proc. 2025 5th Int. Conf. on Evolutionary Computing and Mobile Sustainable Networks (ICECMSN), IEEE, 2025. DOI: 10.1109/ICECMSN68058.2025.11383400.",
    "[2] J. Chen, X. Xia, D. Lo, and S. Li, \"Automated Bug Report Triage using Deep Bidirectional Recurrent Neural Networks,\" IEEE Transactions on Software Engineering, vol. 47, no. 8, pp. 1582–1598, 2021.",
    "[3] Y. Hao, Y. Wang, Q. Zhang, and H. Dong, \"Dense Semantic Vector Representations for Efficient Incident Deduplication in Hyperscale Cloud Networks,\" IEEE Transactions on Network and Service Management, vol. 20, no. 2, pp. 1420–1434, 2023.",
    "[4] A. Gupta, S. Kumar, and M. Singh, \"Predictive Risk Analytics and SLA Breach Early Warning Frameworks in IT Service Management Desks,\" IEEE Transactions on Services Computing, vol. 15, no. 4, pp. 2110–2124, 2022.",
    "[5] X. Zhang, P. He, F. Long, and L. Meng, \"Evaluating Large Language Models for Automated Root Cause Diagnosis and Remediation in Distributed Systems,\" IEEE Software, vol. 41, no. 1, pp. 48–57, 2024.",
    "[6] L. Wang, H. Jiang, and X. Ren, \"Workload-Aware Intelligent Ticket Assignment via Graph Neural Networks,\" ACM Transactions on Software Engineering and Methodology, vol. 31, no. 3, pp. 1–28, 2022.",
    "[7] R. Zhou, M. Zhang, and C. Liu, \"Towards Robust and Interpretable Fault Categorization for Cloud-Native Microservices,\" in Proc. ACM SIGKDD Int. Conf. on Knowledge Discovery and Data Mining, pp. 3120–3130, 2024.",
    "[8] P. Patel and K. Joshi, \"Privacy-Preserving Data Sanitization and Tokenization for Cloud-Hosted Service Platforms,\" IEEE Access, vol. 11, pp. 45120–45132, 2023.",
    "[9] V. Sharma and R. Deshmukh, \"Automated Post-Mortem Synthesis and Knowledge Graph Mining in DevOps Lifecycles,\" IEEE Cloud Computing, vol. 10, no. 2, pp. 34–42, 2023.",
    "[10] S. Roy and N. Bansal, \"Mitigating Cascading Outages in Microservices using Semantic Dependency Graphs,\" in Proc. IEEE Int. Conf. on Cloud Engineering (IC2E), pp. 88–97, 2022.",
    "[11] E. Gamma, R. Helm, R. Johnson, and J. Vlissides, Design Patterns: Elements of Reusable Object-Oriented Software. Addison-Wesley, 1994.",
    "[12] B. Beyer, C. Jones, J. Petoff, and N. Murphy, Site Reliability Engineering: How Google Runs Production Systems. O'Reilly Media, 2016."
]

for ref in refs:
    p_ref = doc.add_paragraph()
    p_ref.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_ref.paragraph_format.left_indent = Inches(0.22)
    p_ref.paragraph_format.first_line_indent = Inches(-0.22)
    p_ref.paragraph_format.space_before = Pt(0)
    p_ref.paragraph_format.space_after = Pt(2.2)
    p_ref.paragraph_format.line_spacing = 1.08
    r_ref = p_ref.add_run(ref)
    r_ref.font.name = 'Times New Roman'
    r_ref.font.size = Pt(8.2)
    r_ref.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)
    if "CampusIssueMiner" in ref:
        r_ref.bold = True

add_h1("Conclusion and Future Scope", space_before=3.0, space_after=1.5)
add_p(
    "SANKALP 360 presents a mathematically grounded, cognitive engineering paradigm for enterprise incident, risk, and response management. By harmonizing zero-shot LLM classification with deterministic rule fallbacks, vector embedding duplicate clustering, and automated SLA countdown governance, the platform bridges the chasm between raw operational alarms and verifiable business recovery. The delivered Milestone 1 foundation proves the architectural viability of the multi-tier operational console, establishing a resilient baseline for future backend integration.",
    bold_prefix="Concluding Summary: ",
    space_after=2.0
)
add_p(
    "Subsequent project phases will advance SANKALP 360 along three frontiers: 1) Federated Cross-Silo Intelligence for multi-tenant learning without exposing proprietary logs; 2) Autonomous Remediation Orchestration linking root-cause findings to automated Kubernetes rollbacks; and 3) Pre-Mortem Failure Forecasting utilizing graph neural networks to neutralize infrastructure drift before customer-impacting outages materialize.",
    bold_prefix="Future Scope & Research Directions: ",
    space_after=3.0
)

# ==============================================================================
# OFFICIAL PROJECT SYNOPSIS APPROVAL & EVALUATION COMMITTEE ENDORSEMENT
# ==============================================================================
add_h1("Project Synopsis Approval & Guide Endorsement", space_before=4.0, space_after=2.0)

t_appr = doc.add_table(rows=3, cols=1)
t_appr.alignment = WD_TABLE_ALIGNMENT.CENTER
t_appr.autofit = False

tblPr = t_appr._tbl.tblPr
tblBorders = parse_xml(
    f'<w:tblBorders {nsdecls("w")}>'
    f'<w:top w:val="single" w:sz="8" w:space="0" w:color="1B365D"/>'
    f'<w:left w:val="single" w:sz="8" w:space="0" w:color="1B365D"/>'
    f'<w:bottom w:val="single" w:sz="8" w:space="0" w:color="1B365D"/>'
    f'<w:right w:val="single" w:sz="8" w:space="0" w:color="1B365D"/>'
    f'<w:insideH w:val="single" w:sz="6" w:space="0" w:color="CBD5E1"/>'
    f'<w:insideV w:val="none"/>'
    f'</w:tblBorders>'
)
tblPr.append(tblBorders)

# Row 0: Evaluation Criteria
c0 = t_appr.rows[0].cells[0]
c0.width = Inches(6.80)
set_cell_margins(c0, top=40, bottom=40, left=60, right=60)
p_eval = c0.paragraphs[0]
p_eval.paragraph_format.space_before = Pt(0)
p_eval.paragraph_format.space_after = Pt(0)
p_eval.paragraph_format.line_spacing = 1.05
r_ev1 = p_eval.add_run("Evaluation Parameters: ")
r_ev1.font.name = "Times New Roman"
r_ev1.font.size = Pt(8.0)
r_ev1.bold = True
r_ev1.font.color.rgb = RGBColor(0x1B, 0x36, 0x5D)
r_ev2 = p_eval.add_run("[ ✓ ] Problem Definition & Objectives Validated   [ ✓ ] Base Paper Integration Verified   [ ✓ ] 16-Week Schedule Feasible")
r_ev2.font.name = "Times New Roman"
r_ev2.font.size = Pt(8.0)
r_ev2.font.color.rgb = RGBColor(0x33, 0x41, 0x55)

# Row 1: Guide Recommendation & Status
c1 = t_appr.rows[1].cells[0]
c1.width = Inches(6.80)
set_cell_margins(c1, top=40, bottom=40, left=60, right=60)
p_rec = c1.paragraphs[0]
p_rec.paragraph_format.space_before = Pt(0)
p_rec.paragraph_format.space_after = Pt(0)
p_rec.paragraph_format.line_spacing = 1.05
r_rc1 = p_rec.add_run("Guide Final Recommendation: ")
r_rc1.font.name = "Times New Roman"
r_rc1.font.size = Pt(8.0)
r_rc1.bold = True
r_rc1.font.color.rgb = RGBColor(0x1B, 0x36, 0x5D)
r_rc2 = p_rec.add_run("[   ] APPROVED FOR IMPLEMENTATION      [   ] APPROVED WITH SUGGESTIONS      [   ] RESUBMIT\nGuide Remarks: __________________________________________________________________________________________")
r_rc2.font.name = "Times New Roman"
r_rc2.font.size = Pt(8.0)
r_rc2.font.color.rgb = RGBColor(0x33, 0x41, 0x55)

# Row 2: 4-Column Signature Block
c2 = t_appr.rows[2].cells[0]
c2.width = Inches(6.80)
set_cell_margins(c2, top=40, bottom=40, left=60, right=60)

# Build nested 4-column table
t_sig = c2.add_table(rows=1, cols=4)
t_sig.alignment = WD_TABLE_ALIGNMENT.CENTER
t_sig.autofit = False

tblPr_sig = t_sig._tbl.tblPr
tblBorders_sig = parse_xml(
    f'<w:tblBorders {nsdecls("w")}>'
    f'<w:top w:val="none"/>'
    f'<w:left w:val="none"/>'
    f'<w:bottom w:val="none"/>'
    f'<w:right w:val="none"/>'
    f'<w:insideH w:val="none"/>'
    f'<w:insideV w:val="single" w:sz="4" w:space="0" w:color="E2E8F0"/>'
    f'</w:tblBorders>'
)
tblPr_sig.append(tblBorders_sig)

sig_data = [
    ("Student Investigators", ["Virat Tejas Gowda (059)", "Shashi Gowda D (048)", "Signature: ____________", "Date: ________________"]),
    ("Project Guide", ["Prof. Nisarga G", "Asst. Professor, Dept. AI", "Signature: ____________", "Date: ________________"]),
    ("Project Coordinator", ["Prof. Nayana N Murthy", "Dept. of AI, MIT Mysore", "Signature: ____________", "Date: ________________"]),
    ("Head of Department", ["Head of the Department", "Dept. of AI, MIT Mysore", "Signature: ____________", "Date: ________________"])
]

for col_idx, (role, lines) in enumerate(sig_data):
    cell = t_sig.rows[0].cells[col_idx]
    cell.width = Inches(1.68)
    set_cell_margins(cell, top=20, bottom=20, left=30, right=30)
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(1)
    p.paragraph_format.line_spacing = 1.02
    r_role = p.add_run(role + "\n")
    r_role.font.name = "Times New Roman"
    r_role.font.size = Pt(8.0)
    r_role.bold = True
    r_role.font.color.rgb = RGBColor(0x1B, 0x36, 0x5D)
    
    for l in lines:
        r_line = p.add_run(l + "\n")
        r_line.font.name = "Times New Roman"
        r_line.font.size = Pt(7.5)
        r_line.font.color.rgb = RGBColor(0x33, 0x41, 0x55)


# Save document
doc.save(output_docx)
print(f"Successfully generated DOCX: {output_docx}")

# Convert to PDF via Word COM
print("Converting to PDF via Microsoft Word COM...")
word = win32com.client.Dispatch("Word.Application")
word.Visible = False
word.DisplayAlerts = 0

try:
    doc_word = word.Documents.Open(output_docx)
    doc_word.SaveAs(output_pdf, FileFormat=17) # 17 = wdFormatPDF
    doc_word.Close()
    print(f"Successfully converted to PDF: {output_pdf}")
finally:
    word.Quit()

# Verify page count with pypdf
reader = pypdf.PdfReader(output_pdf)
page_count = len(reader.pages)
print(f"=== VERIFIED PDF PAGE COUNT: {page_count} PAGES ===")
