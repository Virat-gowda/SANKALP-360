# SANKALP 360 — Deployment & Environment Configuration

## Required Environment Variables (see `.env.example`)
- `DATABASE_URL`: SQLite (`file:./dev.db`) for local demo, or PostgreSQL connection string for production.
- `AUTH_SECRET`: Minimum 16-character secret for NextAuth JWT signing.
- `NEXTAUTH_URL`: Base URL (e.g., `http://localhost:3000`).
- `ANTHROPIC_API_KEY` / `AI_MODEL`: Optional server-side AI provider credentials. When omitted, SANKALP 360 uses deterministic fallback rules clearly labeled `AI-RECOMMENDED · Deterministic Fallback`.
- `SMTP_HOST`, `SMTP_PORT`, `SMTP_USER`, `SMTP_PASS`, `SMTP_FROM`: Optional SMTP credentials (defaults to Dev Outbox `/auth/outbox` and `/notifications` when omitted).
- `TWILIO_*` / `MSG91_*`: Optional SMS provider credentials (defaults to Dev Outbox when omitted).

## Demo Mode vs Real Mode
- **Demo Mode**: SQLite database, Dev Outbox for Email/SMS, `MANUAL_REFERRAL` authority inbox (`DEMO NOTIFICATION — NOT SENT TO AN EXTERNAL AUTHORITY`), deterministic AI fallback when no API key is configured.
- **Real Mode**: PostgreSQL via `DATABASE_URL`, configured `ANTHROPIC_API_KEY`, SMTP/SMS credentials, `WEBHOOK` authority endpoints, and dedicated `npm run worker` background process.
