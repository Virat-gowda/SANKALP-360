# SANKALP 360 — Security & Governance

## Authentication & RBAC
- **Password Hashing**: `bcryptjs` (cost 12) for all stored user passwords.
- **Sessions**: NextAuth v5 beta JWT sessions with Edge/Node split (`src/lib/auth.ts`, `src/lib/auth-edge.ts`, `src/middleware.ts`), `sessionVersion` revocation ("Log out of all devices"), optional TOTP 2FA (`otplib` + encrypted secret), and login lockout protection.
- **Server-Side RBAC**: Every API route calls `requireRole(...)` or `requireAuth()` (`src/lib/rbac.ts`). Public registration (`/api/auth/register`) always assigns `OBSERVER` (Citizen) and rejects privileged role injection.

## Data & Evidence Security
- **Evidence Vault**: Uploaded files are hashed (`SHA-256`), encrypted at rest (`AES-256-GCM`), and tracked via an immutable `EvidenceCustodyLog`.
- **Public Tracker Isolation**: `/track/[code]` and `/api/track/[code]` strip all `INTERNAL` `CaseStatusEvent` records.

## AI Workforce Guardrails
- **Prompt Injection & Secret Redaction** (`src/lib/ai-workforce/security/prompt-injection-guard.ts`): Filters policy-override phrases and redacts API key patterns before external LLM calls.
- **No Self-Privilege or Audit Deletion**: AI employees cannot modify `AIAgentPermission`, delete `AuditEntry` records, or approve their own `AIAgentApproval` requests.
- **Tool Gateway Authorization**: All tool invocations require Zod schema validation + user role check + employee tool permission + domain scope check.
