# SANKALP 360 — Autonomous AI Workforce

## Seeded AI Employees (`npm run ai:seed`)
| Code | Name | Designation | Core Scope |
|---|---|---|---|
| `AI-ADITI` | Aditi Sharma | AI Domain Registration Officer | Inspect domain applications, prepare approval briefs |
| `AI-RAHUL` | Rahul Verma | AI Complaint Intelligence Officer | Classify complaints, extract MRP discrepancies, group duplicates |
| `AI-TANVI` | Tanvi | AI Communication Specialist | Draft citizen updates & notifications (approval-gated) |
| `AI-ARJUN` | Arjun Mehta | AI Evidence Analyst | Inspect SHA-256 custody & metadata (advisory only) |
| `AI-PRIYA` | Priya Nair | AI Legal Research Assistant | Jurisdiction & Legal Metrology guidance (never legal advice) |
| `AI-KARAN` | Karan | AI SLA and Escalation Coordinator | Monitor SLA clocks & overdue queues |
| `AI-NEHA` | Neha | AI Citizen Support Agent | Guide citizens on tracking & domain search |
| `AI-DEV` | Dev | AI Operations Analyst | Compile department KPIs & analytics |
| `AI-RIYA` | Riya | AI Security Analyst | Screen sensitive cases & abuse signals |
| `AI-VIKRAM` | Vikram | AI Department Coordinator | Delegate subtasks across specialists & consolidate |

## Execution Lifecycle & Safety
- **State Machine**: `QUEUED` → `INITIALIZING` → `CONTEXT_LOADING` → `PLANNING` → `RUNNING` → `WAITING_FOR_APPROVAL` / `COMPLETED` / `FAILED` / `CANCELLED`.
- **Tool Execution Gateway** (`src/lib/ai-workforce/tools/tool-gateway.ts`): Every tool call is Zod-validated, checked against both the originating user's RBAC role and the AI employee's `AIAgentPermission` table, and logged to `AIAgentToolCall`.
- **Delegation Guards**: Maximum delegation depth (`2`) and ancestor cycle detection prevent infinite loops.
- **Provider Neutrality**: Uses `ANTHROPIC_API_KEY` / `AI_API_KEY` when configured, otherwise runs deterministic rule-based synthesis clearly labeled `AI-RECOMMENDED · Deterministic Fallback`.
