# SANKALP 360 - Intelligent Incident, Risk & Response Management Platform

> **Milestone 1 Preview**: Enterprise incident triage, response automation, and operational risk mitigation platform.

---

## 🌟 Executive Summary

**SANKALP 360** is designed for modern engineering teams, SREs, and Security Operations Centers (SecOps) to detect, triage, coordinate, and resolve high-severity operational incidents before customer SLAs are compromised.

This first milestone delivers a clean, resilient, interactive TypeScript-based web application with:
- **Operations Dashboard**: Real-time KPI summary cards (Open Incidents, Critical P1s, Overdue count, SLA compliance %), severity distribution metrics, and responder squad readiness.
- **Incident Console**: Full incident table with status badges, priority markers, search, multi-faceted filtering (status, priority, category, team), and interactive lifecycle updates.
- **Incident Declaration**: Usable new incident form with client-side field validation, dynamic SLA calculation, and immediate dispatch into the live state.
- **Incident Inspection & War Room**: Deep-dive details page with diagnostic logs, impacted service topology, SLA breach timers, and an interactive audit trail / timeline where responders can post remediation notes.
- **My Tasks**: Tactical responder action items tracking containment tasks with live completion status toggling.
- **Response Squads**: On-call rosters, secondary backups, and escalation tiers with simulated squad paging.
- **SLA & Compliance Reports**: Executive audit readiness metrics, MTTR tracking, and full CSV / JSON compliance export.
- **Settings & Demo State Controls**: Workspace timezones, notification triggers, and one-click demo data reset.

---

## ⚠️ Synthetic Demo Dataset Notice

**Notice for Evaluators:**
All incident records, service names, and responder identities in this preview milestone are **fictional and synthetic**. No external databases, third-party credentials, or proprietary customer data are connected.

---

## 🛠️ Technology Stack

- **Framework**: [Next.js 15 (App Router)](https://nextjs.org/)
- **UI Library**: [React 19](https://react.dev/)
- **Language**: [TypeScript](https://www.typescriptlang.org/) (Strict Mode)
- **Styling**: [Tailwind CSS](https://tailwindcss.com/)
- **Iconography**: [Lucide React](https://lucide.dev/)
- **State Architecture**: React Context with browser `localStorage` persistence and fallback seed data

---

## 🚀 Quickstart & Local Installation

### Prerequisites
- **Node.js**: v18.17+ or v20+ or v24+ (Tested on Node v24.13.0)
- **Package Manager**: `npm` (v10+ or v11+)

### 1. Clone & Enter Directory
```bash
cd "c:\Users\Administrator\OneDrive\Desktop\mini project"
```

### 2. Install Dependencies
```bash
npm install
```

### 3. Run the Development Server
```bash
npm run dev
```

Open your browser and navigate to:
```
http://localhost:3000
```

### 4. Build for Production & Verify
To verify TypeScript types and production compilation:
```bash
npm run build
npm run start
```

---

## 📁 Project Architecture

```
mini project/
├── src/
│   ├── app/                               # Next.js 15 App Router Routes
│   │   ├── globals.css                    # Tailwind CSS directives & enterprise tokens
│   │   ├── layout.tsx                     # Global Root Layout & IncidentProvider wrap
│   │   ├── page.tsx                       # Dashboard: KPIs, severity graphs, stream
│   │   ├── incidents/
│   │   │   ├── page.tsx                   # Incidents Table with search & multi-filter
│   │   │   ├── new/
│   │   │   │   └── page.tsx               # Incident Declaration form
│   │   │   └── [id]/
│   │   │       └── page.tsx               # Incident Details, SLA timer & audit trail
│   │   ├── tasks/
│   │   │   └── page.tsx                   # My Tasks: Responder action items
│   │   ├── teams/
│   │   │   └── page.tsx                   # Teams, rosters & escalation tiers
│   │   ├── reports/
│   │   │   └── page.tsx                   # SLA analytics & CSV/JSON export
│   │   └── settings/
│   │       └── page.tsx                   # Settings & demo state reset
│   ├── components/
│   │   ├── layout/
│   │   │   ├── app-shell.tsx              # App wrapper, demo banner & toast alerts
│   │   │   ├── header.tsx                 # Header with global search & notifications
│   │   │   └── sidebar.tsx                # Enterprise navigation with count badges
│   │   ├── dashboard/
│   │   │   └── metric-card.tsx            # Reusable KPI summary card
│   │   ├── incidents/
│   │   │   ├── incident-filters.tsx       # Search, status/priority/team filters
│   │   │   ├── incident-table.tsx         # Responsive table with inline transitions
│   │   │   └── incident-form.tsx          # Form validation & dispatch
│   │   └── ui/
│   │       ├── category-badge.tsx         # Pill badge for incident category
│   │       ├── priority-badge.tsx         # P1-P4 color-coded severity badge
│   │       └── status-badge.tsx           # Open/Investigating/Resolved pulse badge
│   ├── context/
│   │   └── incident-context.tsx           # Global state, audit logging & metrics
│   ├── lib/
│   │   └── demo-data.ts                   # Realistic synthetic seed dataset
│   └── types/
│       └── incident.ts                    # TypeScript domain interfaces & types
├── package.json                           # Dependencies & scripts
├── tailwind.config.ts                     # Enterprise styling tokens
├── tsconfig.json                          # Strict TypeScript configuration
└── next.config.mjs                        # Next.js application configuration
```

---

## 🗺️ Roadmap & Future Milestones

The data models and component architecture in SANKALP 360 have been structured specifically for modular extension:

1. **Milestone 2: Database Persistence & Auth**
   - Connect PostgreSQL via Prisma or Drizzle ORM.
   - NextAuth.js / Auth.js with RBAC (Role-Based Access Control) for Incident Commanders, SREs, and Read-Only Observers.
2. **Milestone 3: Intelligent AI Classification & Triage**
   - Automated root cause suggestions and deduplication using LLM analysis.
   - Smart team assignment rules based on historical resolution times.
3. **Milestone 4: Real-time Communication & Automated War Rooms**
   - WebSockets for live collaborative incident updates.
   - Slack / Microsoft Teams / PagerDuty webhook dispatching.
   - Automated SLA countdown notifications and paging escalation ladders.
