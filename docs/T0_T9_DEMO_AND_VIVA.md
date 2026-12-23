# SANKALP 360 — Live Demo Script & Viva Q&A

## 7–10 Minute Live Demo Flow

1. **Calm Adaptive UI & Accessibility (`1 min`):**
   - Open `/ui-preview`. Switch between **Light (`#FAF8F5`)**, **Comfort Warm**, and **Calm Dark (`#12151C`)**. Toggle **Dyslexia-Friendly Font** and show automated WCAG contrast scores.
2. **Real-Time Tracking & Visibility Separation (`2 min`):**
   - Open `/track/SK-2026-360101` while signed out (`Public View` — confirm `INTERNAL_ONLY_NOTE` is hidden).
   - Sign in as Admin (`admin@sankalp360.dev` / `admin@sankalp`), refresh `/track/SK-2026-360101` (`Staff View` — internal note + live composer appear).
3. **Controllable Demo Clock & Escalation Ladder (`2 min`):**
   - Open `/control-room`. Click **+1 Day** to advance the simulated clock and trigger **Run Ladder Sweep**. Watch cases automatically advance from L0 → L1/L2 Kanban columns with idempotency keys preventing double-fires.
4. **AI-Assisted Extension Queue (`1.5 min`):**
   - Open `/admin/extensions`. Point out the **AI-Generated Advisory Assessment** badge (`LIKELY_GENUINE / UNCLEAR / LIKELY_NOT_GENUINE`). Enter a decision note and approve 1 day or reject — verify the tracker and notification outbox update.
5. **Amazon-Style Delivery Notifications & DLT SMS (`1 min`):**
   - Open `/notifications`. Preview the branded HTML tracking email iframe, send a **Sensitive Redaction** test, and show the **India TRAI DLT SMS Template Registry**.
6. **3-Tap Emergency SOS & Demo Responder Console (`1.5 min`):**
   - Open `/sos`. Emphasize the **Call 112 First** official helpline buttons. Complete the 3-tap TEST/DEMO SOS flow, open `/emergency/console`, and click **Acknowledge Alert**.

## Key Viva Q&A Notes

- **Q: How do you prove internal staff notes never leak to customers?**
  - Server-side DTO projection (`projectCaseTrackerDTO` in `src/lib/dal/tracker.ts`) strips every `INTERNAL` event and `staffTelemetry` field before JSON/SSE serialization. Covered by unit tests (`tracker-visibility.test.ts`) and Playwright E2E assertions.
- **Q: How do you prevent duplicate escalations when cron runs every minute?**
  - Every escalation creates a deterministic unique `idempotencyKey` (`esc:<incidentId>:<stageKey>:L<level>`) enforced by a SQLite/Postgres `@unique` constraint.
- **Q: Does AI approve or reject extensions or replace doctors/police?**
  - No. AI (`src/lib/ai/extension-advisor.ts`) is strictly advisory, redacts PII before leaving the server, falls back to local deterministic rules offline, and requires a human admin note to decide. Emergency SOS always displays official `tel:112` links first and routes demo drills strictly to `isDemoStation: true` stations.
- **Q: How does live location sharing protect user privacy?**
  - Sharing requires explicit consent (`consentGiven: true`), enforces a 15–60 min expiry TTL, provides an instant Stop button, stores only a SHA-256 token hash, and coarsens coordinates (~1 km grid) upon stop/expiry.
