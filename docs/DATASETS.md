# SANKALP 360 — Reference & Synthetic Test Datasets

## A. Reference Dataset (Regulatory, Domain & Authority Metadata)
- **Built-in Domains (`src/lib/corporate-floor/rooms.ts` + `src/lib/ai-workforce/seed-workforce.ts`)**: 7 core operational domains (`consumer-legal`, `police-safety`, `restaurants-cafes`, `government-civic`, `education`, `online-shopping`, `sre-operations`).
- **Authority Registry (`SEED_AUTHORITIES` in `src/lib/ai-workforce/seed-workforce.ts`)**: 13 configurable regulatory and compliance authorities (Consumer Protection, Legal Metrology, Police 112, Cyber Crime 1930, Municipal, Food Safety FSSAI, Fire 101, Health, Education, Labour, Transport RTO, Corporate Compliance, IT Security).
- **Emergency Helplines (`EmergencyContactNumber`)**: Official Indian emergency helplines (`112`, `100`, `101`, `102`, `1091`, `1098`) stored with verification URLs and admin-editable status.
- **DLT-Ready SMS Templates (`SmsTemplateRegistry`)**: Structured templates aligned with TRAI DLT registration fields.

## B. Synthetic Test Dataset (Clearly Labelled Demo Data)
- **Core Incident & Tracking Seed (`src/lib/seed-service.ts`, `src/lib/tracker/seed-tracking.ts`)**: Demo incidents `INC-360-101`..`112` (`SK-2026-360101`..), SLA clocks, escalation events, and extension requests.
- **7-Domain Corporate Floor Dataset (`src/lib/corporate-floor/seed-floor.ts`)**: 12 active synthetic cases (`INC-360-901`..`912` / `SK-2026-360901`..`912`) across all 7 domains with tasks and escalation handoffs.
- **AI Workforce Seed (`src/lib/ai-workforce/seed-workforce.ts`)**: 10 fictional AI employees (`AI-ADITI`, `AI-RAHUL`, `AI-TANVI`, `AI-ARJUN`, `AI-PRIYA`, `AI-KARAN`, `AI-NEHA`, `AI-DEV`, `AI-RIYA`, `AI-VIKRAM`) with scoped `AIAgentPermission` records.
- **Sample Encrypted Evidence (`src/lib/evidence/seed-evidence.ts`)**: `sample_receipt_proof.png` encrypted with `AES-256-GCM` and hashed with `SHA-256`.

## Commands
- Seed base DB: `npm run db:seed`
- Seed AI Workforce & Domains: `npm run ai:seed`
- Reset & re-seed demo data (Admin only): `POST /api/demo/reset` or `npm run db:reset`
