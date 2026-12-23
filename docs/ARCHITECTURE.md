# SANKALP 360 — System Architecture

## High-Level Architecture
SANKALP 360 unifies multi-domain complaint intake, real-time tracking, emergency SOS, an autonomous AI Workforce, and government authority routing on a single shared Next.js 15 + Prisma + SQLite/PostgreSQL backend.

```
Citizen / Admin / Staff Browser
   │  (Next.js App Router + React Query + SSE /api/events/global)
   ▼
API Layer (src/app/api/*)
   ├─ Auth & RBAC Guard (src/lib/rbac.ts + NextAuth v5)
   ├─ Dynamic Domain Registry & Global Search (src/lib/domains/service.ts)
   ├─ Complaint Intake + SLA + Dedup + Evidence Vault (AES-256-GCM + SHA-256)
   ├─ Authority Routing Engine (src/lib/authorities/engine.ts)
   └─ AI Workforce Engine (src/lib/ai-workforce/)
         ├─ Agent Runtime & State Machine (core/)
         ├─ Controlled Tool Execution Gateway (tools/)
         ├─ 3-Layer Memory (memory/)
         ├─ Human Approval Engine (approvals/)
         ├─ Durable DB Task Queue & Worker (scheduler/ + src/workers/ai-worker.ts)
         └─ Provider-Neutral Model Adapter + Deterministic Fallback (providers/)
   ▼
Prisma ORM 5.22 ──► SQLite (dev/demo) / PostgreSQL (production)
```

## Real-Time Synchronization
- **Global Bus (`src/lib/realtime/global-bus.ts`)**: Broadcasts `incident_created`, `emergency_created`, `escalation_updated`, `domain_approved`, `ai_agent_event`, and `authority_referral_updated` over SSE (`/api/events/global`) with 5s polling fallback for 2-laptop demos.
- **Public Case Tracker (`/track/[code]`)**: Strictly filters `CaseStatusEvent` by `visibility = "PUBLIC"` so `INTERNAL` notes never leak.
