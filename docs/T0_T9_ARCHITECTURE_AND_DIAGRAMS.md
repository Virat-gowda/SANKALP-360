# SANKALP 360 (Track T0–T9) — Architecture, Diagrams & Status

> **Note:** SANKALP 360 does not replace emergency services (always call `112` first) and does not file directly in courts or police systems. Demo responders are explicitly labeled `TEST/DEMO`.

## 1. Tracking State Machine

```mermaid
stateDiagram-v2
    [*] --> Submitted
    Submitted --> Received
    Received --> UnderReview
    UnderReview --> Assigned
    Assigned --> InProgress
    InProgress --> Paused: Awaiting User Info
    Paused --> InProgress: Resumed (Deadline Adjusted)
    InProgress --> Escalated: SLA Breach / Window Timeout
    Escalated --> InProgress: Supervisor Action / Extension
    InProgress --> Resolved
    Resolved --> Closed
    Closed --> [*]
```

## 2. Escalation Ladder (L0 → L3)

```mermaid
flowchart LR
    L0["L0: Assignee (Warn at 50% & 80%)"] -->|Deadline Breached| L1["L1: Team Supervisor"]
    L1 -->|No Response in Window| L2["L2: Domain Admin"]
    L2 -->|No Response in Window| L3["L3: Platform Admin"]
    L1 -->|"Take Over / Reassign / Request Extension"| R["Resolved / Updated Timeline"]
```

## 3. Extension Request Sequence (AI Advisory + Human Decision)

```mermaid
sequenceDiagram
    participant S as Staff / Responder
    participant API as /api/extensions
    participant AI as Advisory Assessor (Claude / Fallback)
    participant A as Admin Queue
    participant U as Reporter Tracker (/track/[code])

    S->>API: POST extension request (category, reason, days)
    API->>AI: Redact PII -> assess genuineness & caps
    AI-->>API: LIKELY_GENUINE / UNCLEAR / LIKELY_NOT_GENUINE (Advisory)
    API-->>A: Pending ExtensionRequest + AI badge + warnings
    A->>API: PATCH decision (APPROVED / PARTIAL / REJECTED + note)
    API-->>U: SSE timeline update + delivery email outbox
```

## 4. Emergency SOS Sequence (TEST/DEMO Mode)

```mermaid
sequenceDiagram
    participant C as Citizen (/sos)
    participant API as POST /api/emergency/alerts
    participant DB as SQLite/Prisma (Demo Stations Only)
    participant R as Responder Console (/emergency/console)

    C->>C: Display 112 / 100 / 101 / 102 / 108 / 1091 / 1098 tel: buttons first
    C->>API: 3-Tap SOS (Type + Location + Send)
    API->>DB: Save EmergencyAlert + P1 Incident + SMS Outbox
    DB-->>R: Show TEST/DEMO Alert (Call 112 warning until ack)
    R->>API: POST /ack (ACKNOWLEDGED / EN_ROUTE)
    API-->>C: Live Tracker SSE update ("Acknowledged by ...")
```

## 5. India TRAI DLT SMS Registration Checklist
Before sending real carrier SMS messages (via MSG91/Twilio), register:
1. **Principal Entity ID** on a TRAI-approved DLT portal.
2. **Header / Sender ID** (configured draft: `SNKLP3`).
3. **Content Templates** stored in `SmsTemplateRegistry` (`{#var#}` placeholders matching exact approved strings).

## 6. Implemented vs Future Scope

| Feature | Status |
|---|---|
| Calm Adaptive UI (Light `#FAF8F5`, Dark `#12151C`, Comfort, Text Slider, Lexend Dyslexic Font) | **Implemented** |
| Real-Time Case Tracking (`/track/[code]`, SSE + 5s polling fallback, `PUBLIC`/`INTERNAL` guard) | **Implemented** |
| Business-Hours SLA Clock, India 2026 Holidays, Pause/Resume & Controllable Demo Clock | **Implemented** |
| Escalation Ladder (L0–L3, idempotent unique keys, supervisor response actions) | **Implemented** |
| Extension Requests (PII-redacted Claude API + rule fallback, caps, admin inbox) | **Implemented** |
| Delivery-Style HTML Emails, DLT SMS Registry, Quiet Hours, Emergency Bypass & Outbox | **Implemented** |
| Location Sharing (consent, TTL, stop/coarsen, Haversine nearest station routing, OSM embed) | **Implemented** |
| 3-Tap Emergency SOS, Verified Helplines (`112..1098`), EN/HI/KN detector, TEST/DEMO Console | **Implemented** |
| Operations Control Room (`/control-room`, Kanban L0–L3, breach/escalation/extension KPIs) | **Implemented** |
| Live Carrier SMS/WhatsApp, Official Police/Court/e-Daakhil APIs, Multi-region Redis SSE | **Future Scope** |
