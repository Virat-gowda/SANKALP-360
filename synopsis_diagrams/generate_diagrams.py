import matplotlib.pyplot as plt
import matplotlib.patches as patches
import os

scratch_dir = r'C:/Users/Administrator/.gemini/antigravity/brain/51731d2f-06b6-4d14-aa46-36fbc7476684/scratch'
os.makedirs(scratch_dir, exist_ok=True)

# Set high DPI and font
plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['font.size'] = 9

# ==========================================
# DIAGRAM 1: SANKALP 360 SYSTEM ARCHITECTURE
# ==========================================
fig, ax = plt.subplots(figsize=(10, 6.2), dpi=300)
ax.set_xlim(0, 100)
ax.set_ylim(0, 100)
ax.axis('off')

# Title
ax.text(50, 97, "SANKALP 360: Intelligent Incident, Risk & Response Architecture", 
        ha='center', va='center', fontsize=12, fontweight='bold', color='#0f172a')

# Tier 1: Client & Ingestion Layer
tier1_bg = patches.FancyBboxPatch((2, 73), 96, 20, boxstyle="round,pad=0.5", ec="#cbd5e1", fc="#f8fafc", lw=1.2)
ax.add_patch(tier1_bg)
ax.text(4, 90.5, "TIER 1: PRESENTATION & MULTI-CHANNEL INGESTION LAYER", fontsize=8.5, fontweight='bold', color='#334155')

box1 = patches.FancyBboxPatch((4, 75), 21, 13, boxstyle="round,pad=0.3", ec="#6366f1", fc="#eef2ff", lw=1.2)
ax.add_patch(box1)
ax.text(14.5, 83, "Next.js 15 Web Console\n(React 19, TypeScript)\nIncident Desk, War Room, Tasks", ha='center', va='center', fontsize=7.5, color='#1e1b4b')

box2 = patches.FancyBboxPatch((28, 75), 21, 13, boxstyle="round,pad=0.3", ec="#0284c7", fc="#f0f9ff", lw=1.2)
ax.add_patch(box2)
ax.text(38.5, 83, "Monitoring Webhooks\nDatadog, Prometheus, SIEM,\nAWS CloudWatch Alerts", ha='center', va='center', fontsize=7.5, color='#082f49')

box3 = patches.FancyBboxPatch((52, 75), 21, 13, boxstyle="round,pad=0.3", ec="#059669", fc="#ecfdf5", lw=1.2)
ax.add_patch(box3)
ax.text(62.5, 83, "ChatOps & Ingestion\nSlack, Email Forwarders,\nUser Portal Submission", ha='center', va='center', fontsize=7.5, color='#064e3b')

box4 = patches.FancyBboxPatch((76, 75), 20, 13, boxstyle="round,pad=0.3", ec="#d97706", fc="#fffbeb", lw=1.2)
ax.add_patch(box4)
ax.text(86, 83, "Identity & Access\nJWT, NextAuth, RBAC\n(Commander, SRE, Observer)", ha='center', va='center', fontsize=7.5, color='#78350f')

# Tier 2: API Gateway & Service Orchestration
tier2_bg = patches.FancyBboxPatch((2, 46), 96, 23, boxstyle="round,pad=0.5", ec="#cbd5e1", fc="#f8fafc", lw=1.2)
ax.add_patch(tier2_bg)
ax.text(4, 66.5, "TIER 2: API GATEWAY & MICRO-ORCHESTRATION LAYER (Node.js / Express / Next.js API)", fontsize=8.5, fontweight='bold', color='#334155')

box5 = patches.FancyBboxPatch((4, 48), 21, 16, boxstyle="round,pad=0.3", ec="#4f46e5", fc="#ffffff", lw=1.2)
ax.add_patch(box5)
ax.text(14.5, 56, "Triage & Ingestion\nController\n* Input Validation (Zod)\n* Rate Limiter & Edge Guard\n* PII Masking Preprocessor", ha='center', va='center', fontsize=7.2, color='#1e293b')

box6 = patches.FancyBboxPatch((28, 48), 21, 16, boxstyle="round,pad=0.3", ec="#4f46e5", fc="#ffffff", lw=1.2)
ax.add_patch(box6)
ax.text(38.5, 56, "Dynamic Risk & SLA\nCalculation Engine\n* Multi-factor Priority Matrix\n* Breach Countdown Worker\n* Escalation Ladder Trigger", ha='center', va='center', fontsize=7.2, color='#1e293b')

box7 = patches.FancyBboxPatch((52, 48), 21, 16, boxstyle="round,pad=0.3", ec="#4f46e5", fc="#ffffff", lw=1.2)
ax.add_patch(box7)
ax.text(62.5, 56, "Smart Squad Routing\n& Dispatch Engine\n* On-Call Roster Lookup\n* Workload Balancing\n* Secondary Backup Alert", ha='center', va='center', fontsize=7.2, color='#1e293b')

box8 = patches.FancyBboxPatch((76, 48), 20, 16, boxstyle="round,pad=0.3", ec="#4f46e5", fc="#ffffff", lw=1.2)
ax.add_patch(box8)
ax.text(86, 56, "Async Task Queue\n& Event Bus\n* BullMQ Job Scheduling\n* Redis Event Pub/Sub\n* Retry & Dead Letter Queue", ha='center', va='center', fontsize=7.2, color='#1e293b')

# Tier 3: Intelligent AI Engine Tier
tier3_bg = patches.FancyBboxPatch((2, 22), 96, 20, boxstyle="round,pad=0.5", ec="#cbd5e1", fc="#f8fafc", lw=1.2)
ax.add_patch(tier3_bg)
ax.text(4, 39.5, "TIER 3: INTELLIGENT COGNITIVE & NLP TRIAGE ENGINE", fontsize=8.5, fontweight='bold', color='#334155')

box9 = patches.FancyBboxPatch((4, 24), 28, 13, boxstyle="round,pad=0.3", ec="#7c3aed", fc="#f5f3ff", lw=1.2)
ax.add_patch(box9)
ax.text(18, 30.5, "LLM Extraction & Classification\n* Domain Entity Extraction (Services, Logs)\n* Severity & Category Zero-Shot Inference\n* Fallback Regex / Keyword Rule Engine", ha='center', va='center', fontsize=7.2, color='#3b0764')

box10 = patches.FancyBboxPatch((36, 24), 28, 13, boxstyle="round,pad=0.3", ec="#7c3aed", fc="#f5f3ff", lw=1.2)
ax.add_patch(box10)
ax.text(50, 30.5, "Semantic Duplicate Detection\n* Vector Embedding Generator\n* Cosine Similarity Clustering (>0.85)\n* Incident Flood Deduplication & Linker", ha='center', va='center', fontsize=7.2, color='#3b0764')

box11 = patches.FancyBboxPatch((68, 24), 28, 13, boxstyle="round,pad=0.3", ec="#7c3aed", fc="#f5f3ff", lw=1.2)
ax.add_patch(box11)
ax.text(82, 30.5, "Root Cause & Post-Mortem AI\n* Stacktrace & Diagnostic Summarizer\n* Remediation Playbook Suggestion\n* Post-Mortem Report Drafting", ha='center', va='center', fontsize=7.2, color='#3b0764')

# Tier 4: Data Persistence & Storage Layer
tier4_bg = patches.FancyBboxPatch((2, 2), 96, 17, boxstyle="round,pad=0.5", ec="#cbd5e1", fc="#f8fafc", lw=1.2)
ax.add_patch(tier4_bg)
ax.text(4, 16.5, "TIER 4: SECURE DATA PERSISTENCE & STORAGE LAYER", fontsize=8.5, fontweight='bold', color='#334155')

box12 = patches.FancyBboxPatch((4, 4), 28, 10.5, boxstyle="round,pad=0.3", ec="#047857", fc="#f0fdf4", lw=1.2)
ax.add_patch(box12)
ax.text(18, 9.2, "PostgreSQL Relational DB (Prisma)\nIncidents, Users, Squads, Tasks, SLAs", ha='center', va='center', fontsize=7.2, color='#064e3b')

box13 = patches.FancyBboxPatch((36, 4), 28, 10.5, boxstyle="round,pad=0.3", ec="#b45309", fc="#fffbeb", lw=1.2)
ax.add_patch(box13)
ax.text(50, 9.2, "Immutable Audit Trail\nCryptographic Chain & State Transitions", ha='center', va='center', fontsize=7.2, color='#78350f')

box14 = patches.FancyBboxPatch((68, 4), 28, 10.5, boxstyle="round,pad=0.3", ec="#0369a1", fc="#f0f9ff", lw=1.2)
ax.add_patch(box14)
ax.text(82, 9.2, "Secure Object Storage\nDiagnostic Logs, Screenshots, Evidence", ha='center', va='center', fontsize=7.2, color='#0c4a6e')

# Vertical Flow Arrows between Tiers
for x_pos in [14.5, 38.5, 62.5, 86]:
    ax.annotate("", xy=(x_pos, 70), xytext=(x_pos, 74.5), arrowprops=dict(arrowstyle="->", color="#64748b", lw=1.2))
    ax.annotate("", xy=(x_pos, 42.5), xytext=(x_pos, 47.5), arrowprops=dict(arrowstyle="->", color="#64748b", lw=1.2))
    ax.annotate("", xy=(x_pos, 19.5), xytext=(x_pos, 23.5), arrowprops=dict(arrowstyle="->", color="#64748b", lw=1.2))

plt.tight_layout()
arch_path = os.path.join(scratch_dir, "architecture_diagram.png")
plt.savefig(arch_path, dpi=300, bbox_inches='tight')
plt.close()
print(f"Generated: {arch_path}")

# ==========================================
# DIAGRAM 2: CORE WORKFLOW LIFECYCLE
# ==========================================
fig, ax = plt.subplots(figsize=(10, 3.8), dpi=300)
ax.set_xlim(0, 100)
ax.set_ylim(0, 40)
ax.axis('off')

ax.text(50, 37, "SANKALP 360: End-to-End Incident Response Lifecycle Workflow", 
        ha='center', va='center', fontsize=11, fontweight='bold', color='#0f172a')

steps = [
    ("1. REPORT", "Multi-Channel\nIntake & Logs", "#e0e7ff", "#4338ca"),
    ("2. UNDERSTAND", "AI Extraction &\nPII Masking", "#f5f3ff", "#6d28d9"),
    ("3. PRIORITIZE", "Dynamic Risk Matrix\n& Deduplication", "#fee2e2", "#b91c1c"),
    ("4. ASSIGN", "On-Call Squad &\nWorkload Routing", "#fef3c7", "#b45309"),
    ("5. TRACK", "Live SLA Timer &\nTask Breakdown", "#ecfdf5", "#047857"),
    ("6. ESCALATE", "Tier Breach &\nPaging Triggers", "#ffedd5", "#c2410c"),
    ("7. RESOLVE", "War Room Action &\nRoot Cause Fix", "#f0fdf4", "#15803d"),
    ("8. ANALYZE", "Post-Mortem & SOC2\nCompliance Packet", "#f0f9ff", "#0369a1")
]

x_start = 2
w = 9.8
h = 24
y = 7

for i, (title, desc, bg, border) in enumerate(steps):
    x = x_start + i * 12.2
    box = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.3", ec=border, fc=bg, lw=1.3)
    ax.add_patch(box)
    ax.text(x + w/2, y + 19, title, ha='center', va='center', fontsize=7.2, fontweight='bold', color=border)
    ax.text(x + w/2, y + 9.5, desc, ha='center', va='center', fontsize=6.5, color='#334155')
    
    # Arrow to next
    if i < len(steps) - 1:
        ax.annotate("", xy=(x + w + 2.2, y + 12), xytext=(x + w + 0.2, y + 12),
                    arrowprops=dict(arrowstyle="->", color="#94a3b8", lw=1.5))

plt.tight_layout()
workflow_path = os.path.join(scratch_dir, "workflow_diagram.png")
plt.savefig(workflow_path, dpi=300, bbox_inches='tight')
plt.close()
print(f"Generated: {workflow_path}")
