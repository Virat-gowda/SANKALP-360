import matplotlib.pyplot as plt
import matplotlib.patches as patches
import os

scratch_dir = r"C:\Users\Administrator\.gemini\antigravity\brain\51731d2f-06b6-4d14-aa46-36fbc7476684\scratch"
output_path = os.path.join(scratch_dir, "new_flowchart_diagram.png")
workspace_path = r"c:\Users\Administrator\OneDrive\Desktop\mini project\synopsis_diagrams\new_flowchart_diagram.png"

# Setup high DPI figure (16:7 aspect ratio)
fig, ax = plt.subplots(figsize=(15.5, 6.8), dpi=300)
ax.set_xlim(0, 155)
ax.set_ylim(0, 68)
ax.axis("off")

# Title Header
ax.text(77.5, 64.5, "SANKALP 360: End-to-End Cognitive Incident Response Workflow",
        ha="center", va="center", fontsize=15.5, fontweight="bold", color="#0F172A", fontfamily="sans-serif")
ax.text(77.5, 61.5, "Unified 5-Stage Operational Dataflow: Ingestion → Privacy Guard → AI Triage → Deduplication & Risk → Containment & Audit",
        ha="center", va="center", fontsize=9.8, color="#475569", fontfamily="sans-serif")

# Helper for drawing rounded cards
def draw_card(ax, x, y, w, h, bg_color, border_color, lw=1.5, r=1.0):
    box = patches.FancyBboxPatch((x, y), w, h,
                                boxstyle=f"round,pad={r}",
                                ec=border_color, fc=bg_color, lw=lw, zorder=2)
    ax.add_patch(box)
    return box

# Helper for directional arrows
def draw_arrow(ax, x1, y1, x2, y2, color="#2563EB", lw=2.0, style="->"):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle=style, color=color, lw=lw,
                                mutation_scale=14, shrinkA=2, shrinkB=2), zorder=5)

# ==============================================================================
# 5 LIFECYCLE COLUMNS
# ==============================================================================
col_w = 27.5
cols = [
    {"num": "1", "title": "INGESTION", "sub": "Multi-Channel Intake", "color": "#2563EB", "x": 3.5},
    {"num": "2", "title": "PRIVACY GUARD", "sub": "Data Sanitization", "color": "#0284C7", "x": 33.5},
    {"num": "3", "title": "AI & TRIAGE", "sub": "Cognitive Engine", "color": "#7C3AED", "x": 63.5},
    {"num": "4", "title": "DECISION & RISK", "sub": "Vector & SLA Matrix", "color": "#D97706", "x": 93.5},
    {"num": "5", "title": "DISPATCH & AUDIT", "sub": "Containment & SOC2", "color": "#059669", "x": 123.5}
]

# Draw Column Containers
for col in cols:
    x = col["x"]
    draw_card(ax, x, 2.5, col_w, 55.0, "#FFFFFF", "#CBD5E1", lw=1.2, r=1.0)
    
    header_box = patches.FancyBboxPatch((x + 0.8, 51.5), col_w - 1.6, 4.8,
                                        boxstyle="round,pad=0.4",
                                        ec=col["color"], fc=col["color"], lw=1.0, zorder=3)
    ax.add_patch(header_box)
    ax.text(x + col_w / 2, 54.3, f"STAGE {col['num']}: {col['title']}", ha="center", va="center",
            fontsize=9.2, fontweight="bold", color="#FFFFFF", fontfamily="sans-serif", zorder=4)
    ax.text(x + col_w / 2, 52.3, col["sub"], ha="center", va="center",
            fontsize=7.5, color="#E2E8F0", fontfamily="sans-serif", zorder=4)

# ------------------------------------------------------------------------------
# STAGE 1: INGESTION (Col 1)
# ------------------------------------------------------------------------------
draw_card(ax, 5.0, 36.0, 24.5, 13.5, "#EFF6FF", "#BFDBFE", lw=1.4)
ax.text(17.25, 46.2, "Monitoring Webhooks", ha="center", va="center",
        fontsize=9.5, fontweight="bold", color="#1E3A8A", fontfamily="sans-serif")
ax.text(17.25, 40.5, "• Datadog, Prometheus, SIEM\n• AWS CloudWatch Inbound\n• Streaming Telemetry Events\n• Real-Time Asynchronous Ingest",
        ha="center", va="center", fontsize=8.0, color="#334155", fontfamily="sans-serif")

draw_card(ax, 5.0, 18.0, 24.5, 13.5, "#F8FAFC", "#E2E8F0", lw=1.4)
ax.text(17.25, 28.2, "User Portal & ChatOps", ha="center", va="center",
        fontsize=9.5, fontweight="bold", color="#0F172A", fontfamily="sans-serif")
ax.text(17.25, 22.5, "• Next.js Enterprise Incident Desk\n• Slack & Teams Slash Commands\n• RESTful Ingestion Endpoints\n• Multi-Channel Grievance Intake",
        ha="center", va="center", fontsize=8.0, color="#475569", fontfamily="sans-serif")

draw_card(ax, 5.0, 4.5, 24.5, 9.5, "#EFF6FF", "#93C5FD", lw=1.0)
ax.text(17.25, 10.5, "✓ Multi-Channel Intake", ha="center", va="center",
        fontsize=8.5, fontweight="bold", color="#1D4ED8", fontfamily="sans-serif")
ax.text(17.25, 7.0, "Aggregates machine telemetry\nand manual human reports", ha="center", va="center",
        fontsize=7.5, color="#3B82F6", fontfamily="sans-serif")

# Ingestion outputs merge into alleyway at x=32.25
draw_arrow(ax, 29.5, 42.75, 35.0, 42.75, color="#2563EB", lw=2.0)
# From Box 1B: go right to alleyway 32.25, up to 42.75, then into 2A
ax.plot([29.5, 32.25, 32.25], [24.75, 24.75, 42.75], color="#2563EB", lw=2.0, zorder=5)

# ------------------------------------------------------------------------------
# STAGE 2: PRIVACY GUARD (Col 2)
# ------------------------------------------------------------------------------
draw_card(ax, 35.0, 36.0, 24.5, 13.5, "#F0F9FF", "#BAE6FD", lw=1.4)
ax.text(47.25, 46.2, "PII & Secret Sanitizer", ha="center", va="center",
        fontsize=9.5, fontweight="bold", color="#0369A1", fontfamily="sans-serif")
ax.text(47.25, 40.5, "• Regex Boundary Scrubbing\n• Strips API Keys, Tokens & IPs\n• Masks Personal User Data\n• Eliminates Data Leakage",
        ha="center", va="center", fontsize=8.0, color="#334155", fontfamily="sans-serif")

draw_arrow(ax, 47.25, 36.0, 47.25, 31.5, color="#0284C7", lw=1.8)

draw_card(ax, 35.0, 18.0, 24.5, 13.5, "#F8FAFC", "#E2E8F0", lw=1.4)
ax.text(47.25, 28.2, "Payload Normalizer", ha="center", va="center",
        fontsize=9.5, fontweight="bold", color="#0F172A", fontfamily="sans-serif")
ax.text(47.25, 22.5, "• Canonical JSON Schema (Zod)\n• Unifies Stacktraces & Jargon\n• CampusIssueMiner Privacy Rule\n• Prepared for LLM Processing",
        ha="center", va="center", fontsize=8.0, color="#475569", fontfamily="sans-serif")

draw_card(ax, 35.0, 4.5, 24.5, 9.5, "#F0F9FF", "#7DD3FC", lw=1.0)
ax.text(47.25, 10.5, "✓ Zero Data Exposure", ha="center", va="center",
        fontsize=8.5, fontweight="bold", color="#0284C7", fontfamily="sans-serif")
ax.text(47.25, 7.0, "Sanitized data payload\nsafe for AI inference", ha="center", va="center",
        fontsize=7.5, color="#0369A1", fontfamily="sans-serif")

# From Normalizer (Box 2B): right to alleyway 62.25, up to 42.75, right into Box 3A
ax.plot([59.5, 62.25, 62.25], [24.75, 24.75, 42.75], color="#0284C7", lw=2.0, zorder=5)
draw_arrow(ax, 62.25, 42.75, 65.0, 42.75, color="#0284C7", lw=2.0)

# ------------------------------------------------------------------------------
# STAGE 3: AI & TRIAGE (Col 3)
# ------------------------------------------------------------------------------
draw_card(ax, 65.0, 36.0, 24.5, 13.5, "#FAF5FF", "#DDD6FE", lw=1.4)
ax.text(77.25, 46.2, "Cognitive Hybrid Triage", ha="center", va="center",
        fontsize=9.5, fontweight="bold", color="#5B21B6", fontfamily="sans-serif")
ax.text(77.25, 40.5, "• Zero-Shot LLM Domain Classifier\n• 6 Categories (App, Infra, Sec...)\n• Sub-Second Regex Rule Fallback\n• High Availability Architecture",
        ha="center", va="center", fontsize=8.0, color="#334155", fontfamily="sans-serif")

draw_arrow(ax, 77.25, 36.0, 77.25, 31.5, color="#7C3AED", lw=1.8)

draw_card(ax, 65.0, 18.0, 24.5, 13.5, "#F5F3FF", "#C4B5FD", lw=1.4)
ax.text(77.25, 28.2, "Dense Vector Embedding", ha="center", va="center",
        fontsize=9.5, fontweight="bold", color="#6D28D9", fontfamily="sans-serif")
ax.text(77.25, 22.5, "• MiniLM Dense Embeddings (384-d)\n• Contextual Similarity Modeling\n• Indexed in PostgreSQL pgvector\n• Rapid Similarity Computation",
        ha="center", va="center", fontsize=8.0, color="#475569", fontfamily="sans-serif")

draw_card(ax, 65.0, 4.5, 24.5, 9.5, "#FAF5FF", "#C4B5FD", lw=1.0)
ax.text(77.25, 10.5, "✓ Cognitive Classification", ha="center", va="center",
        fontsize=8.5, fontweight="bold", color="#7C3AED", fontfamily="sans-serif")
ax.text(77.25, 7.0, "Accurate categorization with\nsub-second failover safety", ha="center", va="center",
        fontsize=7.5, color="#6D28D9", fontfamily="sans-serif")

draw_arrow(ax, 89.5, 24.75, 96.0, 24.75, color="#7C3AED", lw=2.2)

# ------------------------------------------------------------------------------
# STAGE 4: DECISION & RISK (Col 4)
# ------------------------------------------------------------------------------
draw_card(ax, 95.0, 36.0, 24.5, 13.5, "#FEF2F2", "#FECACA", lw=1.4)
ax.text(107.25, 46.2, "Duplicate Suppression", ha="center", va="center",
        fontsize=9.5, fontweight="bold", color="#991B1B", fontfamily="sans-serif")
ax.text(107.25, 40.5, "• Suppress Secondary Alert Floods\n• Auto-Link to Primary Incident\n• Expand Outage Blast Radius\n• Prevents On-Call Paging Fatigue",
        ha="center", va="center", fontsize=8.0, color="#7F1D1D", fontfamily="sans-serif")

diamond = patches.Polygon([[107.25, 31.0], [118.0, 24.75], [107.25, 18.5], [96.5, 24.75]],
                          closed=True, ec="#D97706", fc="#FEF3C7", lw=1.8, zorder=3)
ax.add_patch(diamond)
ax.text(107.25, 26.0, "Cosine Match?", ha="center", va="center",
        fontsize=9.0, fontweight="bold", color="#92400E", fontfamily="sans-serif", zorder=4)
ax.text(107.25, 22.2, "Sim(va, vb) ≥ 0.85", ha="center", va="center",
        fontsize=7.8, fontweight="bold", color="#B45309", fontfamily="sans-serif", zorder=4)

draw_arrow(ax, 107.25, 31.0, 107.25, 35.5, color="#DC2626", lw=2.0)
ax.text(109.5, 33.2, "YES", fontsize=8.2, fontweight="bold", color="#DC2626")

draw_arrow(ax, 107.25, 18.5, 107.25, 14.5, color="#10B981", lw=2.0)
ax.text(109.5, 16.5, "NO", fontsize=8.2, fontweight="bold", color="#059669")

draw_card(ax, 95.0, 3.5, 24.5, 10.5, "#EEF2FF", "#C7D2FE", lw=1.4)
ax.text(107.25, 11.2, "Dynamic Risk & SLA", ha="center", va="center",
        fontsize=9.2, fontweight="bold", color="#312E81", fontfamily="sans-serif")
ax.text(107.25, 8.2, "R = 0.35S + 0.30I + 0.20T + 0.15E",
        ha="center", va="center", fontsize=7.5, fontweight="bold", color="#4338CA", fontfamily="monospace")
ax.text(107.25, 5.5, "Binds P1–P4 SLA countdown clock",
        ha="center", va="center", fontsize=7.2, color="#3730A3", fontfamily="sans-serif")

# Arrow from Risk (Col 4 Bottom) into Alleyway (x=122.25) -> UP -> Right into Box 5A (Top)
ax.plot([119.5, 122.25, 122.25], [8.75, 8.75, 42.75], color="#4F46E5", lw=2.0, zorder=5)
draw_arrow(ax, 122.25, 42.75, 125.0, 42.75, color="#4F46E5", lw=2.0)
ax.text(122.25, 25.5, "Assign\nSquad", ha="center", va="center",
        fontsize=7.5, fontweight="bold", color="#4F46E5", fontfamily="sans-serif",
        bbox=dict(boxstyle="round,pad=0.2", fc="#FFFFFF", ec="#C7D2FE", lw=1.0), zorder=6)

# ------------------------------------------------------------------------------
# STAGE 5: DISPATCH & AUDIT (Col 5)
# ------------------------------------------------------------------------------
draw_card(ax, 125.0, 36.0, 24.5, 13.5, "#F0FDF4", "#BBF7D0", lw=1.4)
ax.text(137.25, 46.2, "Workload-Aware Dispatch", ha="center", va="center",
        fontsize=9.5, fontweight="bold", color="#065F46", fontfamily="sans-serif")
ax.text(137.25, 40.5, "• On-Call Rotational Squad Lookup\n• Active Queue Load Balancing\n• Secondary Tier Backup Alert\n• Fast Direct Notifications",
        ha="center", va="center", fontsize=8.0, color="#166534", fontfamily="sans-serif")

draw_arrow(ax, 137.25, 36.0, 137.25, 31.5, color="#059669", lw=1.8)

draw_card(ax, 125.0, 18.0, 24.5, 13.5, "#ECFDF5", "#A7F3D0", lw=1.4)
ax.text(137.25, 28.2, "Live SLA Containment", ha="center", va="center",
        fontsize=9.5, fontweight="bold", color="#064E3B", fontfamily="sans-serif")
ax.text(137.25, 22.5, "• Active Redis Countdown Timers\n• 75% Warning & 100% Paging\n• Live War Room Action Center\n• Expedited Incident Resolution",
        ha="center", va="center", fontsize=8.0, color="#047857", fontfamily="sans-serif")

draw_arrow(ax, 137.25, 18.0, 137.25, 14.0, color="#059669", lw=1.8)

draw_card(ax, 125.0, 3.5, 24.5, 10.5, "#F0FDF4", "#86EFAC", lw=1.4)
ax.text(137.25, 11.2, "Cryptographic SOC2 Audit", ha="center", va="center",
        fontsize=9.2, fontweight="bold", color="#14532D", fontfamily="sans-serif")
ax.text(137.25, 8.2, "Immutable Hash-Chained Logs", ha="center", va="center",
        fontsize=7.8, fontweight="bold", color="#15803D", fontfamily="sans-serif")
ax.text(137.25, 5.5, "One-click audit compliance packet", ha="center", va="center",
        fontsize=7.2, color="#166534", fontfamily="sans-serif")

# Save outputs
plt.tight_layout()
plt.savefig(output_path, dpi=300, bbox_inches="tight")
plt.savefig(workspace_path, dpi=300, bbox_inches="tight")
plt.close()

print(f"Generated clean perfected flowchart at {output_path} and {workspace_path}")
