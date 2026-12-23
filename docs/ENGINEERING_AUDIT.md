# SANKALP 360 — Engineering Audit & Stabilization Report

## 1. Baseline Architecture Inspected
- **Framework**: Next.js 15 App Router (`^15.1.7`), React 19 (`^19.0.0`), TypeScript strict (`tsc --noEmit`), Tailwind CSS (`^3.4.17`).
- **Database**: Prisma `5.22.0` + SQLite (`prisma/dev.db`) with 45+ relational models.
- **Auth & RBAC**: NextAuth v5 beta (`@auth/prisma-adapter`, Credentials + JWT sessions, `bcryptjs`, TOTP 2FA via `otplib`), server-side `requireRole` / `requireAuth` (`src/lib/rbac.ts`), Edge/Node split.
- **Existing Verified Capabilities**:
  - Real API-backed `/incidents`, `/tasks`, `/teams`, `/reports`, `/settings`, `/users`
  - Evidence Vault with SHA-256 hashing, AES-256-GCM encryption at rest, and immutable `EvidenceCustodyLog`
  - SLA Engine, Escalation Ladder, Extension Advisor, Notification Outbox + TRAI DLT-ready SMS Registry
  - Emergency SOS (`/sos`, `/emergency/console`), Live Location Sharing (`/location/[token]`), Public Tracker (`/track/[code]`)
  - Corporate Floor (`/corporate-floor`) and Enterprise Visual Workflow Studio (`/workflow-studio`)

## 2. Gaps Found & Fixed During Rebuild
1. **Hardcoded Domain Selector on `/incidents/new`**: `IncidentForm` previously listed only 7 static domains. Fixed by fetching approved domains dynamically from `GET /api/domains` and supporting `?domain=<slug>` deep-links so newly approved domains like `MIT Store` appear immediately.
2. **Missing Product / MRP Overcharge Fields in UI**: Added optional Product Name, Printed MRP (₹), and Amount Charged (₹) inputs in `IncidentForm`, wired to `CreateIncidentSchema` and `POST /api/incidents` (`mrpPaise`, `sellingPricePaise`, `overchargePaise`).
3. **Citizen Access to AI Workforce Chat**: `GET /api/ai-workforce` previously restricted read access to `ADMIN`/`RESPONDER`. Updated to `requireAuth()` so Citizens (`OBSERVER`) can chat with AI employees (`Rahul`, `Arjun`, `Priya`, `Tanvi`) while `POST /api/ai-workforce` employee creation stays `ADMIN`-only.
4. **Role-Scoped Sidebar Navigation**: Filtered operational/admin routes (`Control Room`, `Corporate Floor`, `Workflow Studio`, `Automation`, `Integrations`, `Users`) by role in `src/components/layout/sidebar.tsx`.
5. **Legacy Dark-Only Wrappers**: Removed `isLegacyDarkView` in `AppShell` and converted `/incidents`, `/incidents/[id]`, `/incidents/new`, and `/settings` to theme-aware tokens so **Bright Sky (Light)** and **Cosmic Space (Dark)** apply uniformly.
6. **Simulated Authority Labelling**: Updated `/authorities` to clearly display `DEMO NOTIFICATION — NOT SENT TO AN EXTERNAL AUTHORITY` when `integrationMode !== "WEBHOOK"`.

## 3. Master Prompt Requirement Mapping
| Capability Area | Classification | Notes |
|---|---|---|
| Auth, Registration, Password Policy, TOTP 2FA & RBAC | ALREADY IMPLEMENTED AND VERIFIED | NextAuth v5, `bcryptjs`, `otplib`, server-side `requireRole` / `requireAuth` |
| Dynamic Domain Registry, Admin Approval & Unified Search | ALREADY IMPLEMENTED AND VERIFIED | `Domain`, `DomainApplication`, `DomainAlias`, `/admin/domains`, `/api/search` + `Ctrl+K` |
| MIT Store Over-MRP Intake & Evidence Vault | ALREADY IMPLEMENTED AND VERIFIED | `/incidents/new` dynamic domains + MRP/charged fields, SHA-256 + AES-256-GCM custody |
| AI Intelligence Engine & Authority Routing | ALREADY IMPLEMENTED AND VERIFIED | Zod-validated `aiSummary`, MRP calculation, Legal Metrology + Consumer routing, human approval gate |
| Autonomous AI Workforce, Chat, Tool Gateway & Queue | ALREADY IMPLEMENTED AND VERIFIED | 10 seeded AI employees, `/ai-workforce`, `executeThroughToolGateway`, durable queue + `npm run worker` |
| Corporate Floor 2.0 & Workflow Studio | ALREADY IMPLEMENTED AND VERIFIED | `/corporate-floor` (human + AI wing + live events) & `/workflow-studio` |
| Dual Cosmic Theme System (Cosmic Space + Bright Sky) | ALREADY IMPLEMENTED AND VERIFIED | Global Sun/Moon toggle, OS auto-detect, no-flash script, `/settings`, all console pages theme-aware |
| External Government / SMS / Email Live Integrations | BLOCKED BY EXTERNAL DEPENDENCY | Honest Dev Outbox & `DEMO NOTIFICATION — NOT SENT TO AN EXTERNAL AUTHORITY` used when credentials/APIs are absent |

## 4. Verification Baseline
- `npm run typecheck`: 0 errors
- `npm run lint`: 0 warnings/errors
- `npm test`: 12 Vitest suites / 55 unit tests passed
- `npm run build`: 80 Next.js routes built cleanly
- `npm run test:e2e`: Playwright + `@axe-core/playwright` WCAG 2.1 AA scans passed
