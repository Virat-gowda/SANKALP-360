import matplotlib.pyplot as plt
import matplotlib.patches as patches
import os

scratch_dir = r'C:/Users/Administrator/.gemini/antigravity/brain/51731d2f-06b6-4d14-aa46-36fbc7476684/scratch'
plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['font.size'] = 8

tasks = [
    ("Phase 1: Problem Definition & Literature Survey", 1, 3, "#4f46e5"),
    ("Phase 2: Requirements Analysis & Specification", 2, 4, "#6366f1"),
    ("Phase 3: System & Database Architecture Design", 4, 6, "#0284c7"),
    ("Phase 4: Milestone 1 - Frontend Shell & Triage UI", 6, 9, "#059669"),
    ("Phase 5: Backend API & PostgreSQL / Prisma Setup", 8, 11, "#0d9488"),
    ("Phase 6: AI Classification & Duplicate Engine", 10, 13, "#7c3aed"),
    ("Phase 7: SLA Automation, Escalation & Notifications", 12, 14, "#d97706"),
    ("Phase 8: Comprehensive Testing (Unit, API, E2E)", 13, 15, "#e11d48"),
    ("Phase 9: Final Documentation & Project Defense", 15, 16, "#334155"),
]

fig, ax = plt.subplots(figsize=(10, 4.2), dpi=300)
ax.set_ylim(-0.8, len(tasks))
ax.set_xlim(0.5, 16.5)

# Header & styling
ax.set_yticks(range(len(tasks)))
ax.set_yticklabels([t[0] for t in reversed(tasks)], fontsize=8, fontweight='semibold', color='#1e293b')
ax.set_xticks(range(1, 17))
ax.set_xticklabels([f"W{i}" for i in range(1, 17)], fontsize=8, fontweight='semibold', color='#334155')
ax.set_xlabel("Project Timeline (Weeks 1 to 16)", fontsize=9, fontweight='bold', color='#0f172a', labelpad=8)
ax.set_title("SANKALP 360: Engineering Work Plan & Milestone Implementation Gantt Chart", 
             fontsize=10.5, fontweight='bold', color='#0f172a', pad=12)

# Grid
ax.grid(axis='x', linestyle='--', alpha=0.5, color='#94a3b8')
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_color('#cbd5e1')
ax.spines['bottom'].set_color('#cbd5e1')

# Draw bars
for i, (_, start, end, color) in enumerate(reversed(tasks)):
    width = end - start + 1
    rect = patches.FancyBboxPatch((start - 0.4, i - 0.28), width - 0.2, 0.56,
                                  boxstyle="round,pad=0.15", ec=color, fc=color, alpha=0.88)
    ax.add_patch(rect)
    ax.text((start + end)/2, i, f"Weeks {start}–{end}", ha='center', va='center', 
            fontsize=7, fontweight='bold', color='#ffffff')

plt.tight_layout()
gantt_path = os.path.join(scratch_dir, "gantt_chart.png")
plt.savefig(gantt_path, dpi=300, bbox_inches='tight')
plt.close()
print(f"Generated: {gantt_path}")
