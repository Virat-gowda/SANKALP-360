# SANKALP 360 — Existing System Audit

| Feature / Module | Classification | Verified Implementation Details |
|---|---|---|
| Auth, Registration, Password Policy, TOTP 2FA | Working and verified | NextAuth v5, `bcryptjs`, `otplib`, `/auth/login`, `/auth/register`, `/auth/outbox` |
| RBAC & Row-Level IDOR Isolation | Working and verified | `requireRole()`, `requireAuth()`, `canUserAccessCase()` (403 enforced on cross-user access) |
| Dynamic Domain Registry & Global Search | Working and verified | `/admin/domains`, `/api/domains/*`, `/api/search`, `Ctrl+K` Command Palette |
| MIT Store Over-MRP Complaint Intake | Working and verified | `/incidents/new` dynamic domains, MRP vs charged diff, `aiSummary`, `AuthorityReferral` |
| Multimedia Evidence Vault | Working and verified | Images, Video, Audio, PDF, DOC/DOCX, EML, TXT/CSV; `SHA-256` + `AES-256-GCM` + `EvidenceCustodyLog` |
| Complaint PDF Report Generation | Working and verified | `GET /api/incidents/[id]/pdf` (`%PDF-1.4`) + Download button on `/incidents/[id]` |
| Authority Routing & Human Approval Gate | Working and verified | `/authorities`, 13 configured authorities, `PENDING_APPROVAL` -> human approve, honest demo label |
| Autonomous AI Workforce & Durable Queue | Working and verified | `/ai-workforce`, 10 AI employees, Tool Gateway, 3-layer memory, `npm run worker` |
| Admin-Only Live Employee Tracking Floor-Plan | Working and verified | `/admin/live-tracking`, `GET /api/admin/live-tracking` (`ADMIN`-only), `IN HANDOFF`, hover labels, profile panel |
| Dual Cosmic Theme System (Dark + Light) | Working and verified | `Cosmic Space` + `Bright Sky`, Sun/Moon toggle, OS auto-detect, `localStorage`, no-flash script |
| External Govt APIs / Live SMTP / Live SMS | Blocked by external integration | Honest Dev Outbox & `DEMO NOTIFICATION — NOT SENT TO AN EXTERNAL AUTHORITY` when credentials absent |
