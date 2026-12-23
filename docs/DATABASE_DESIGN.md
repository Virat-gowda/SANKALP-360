# SANKALP 360 — Database Design

Database: SQLite (`prisma/dev.db`) for local/demo execution, portable to PostgreSQL via `DATABASE_URL`.

## Core Model Groups (`prisma/schema.prisma`)
1. **Authentication & RBAC**: `User`, `Account`, `Session`, `VerificationToken`, `AuthToken`, `DevOutboxMessage`.
2. **Dynamic Domain Registry**:
   - `Domain` (approved/published domains, `isBuiltIn`, `status`, `approvedById`)
   - `DomainApplication` (`DRAFT`, `PENDING_REVIEW`, `UNDER_VERIFICATION`, `APPROVED`, `REJECTED`)
   - `DomainAlias` (normalized search aliases)
   - `DomainCategoryConfiguration` (per-domain complaint categories, SLA hours, authority mappings)
3. **Case, SLA, Escalation & Evidence**:
   - `Incident` (links `domainId`, `trackingCode`, `productName`, `mrpPaise`, `sellingPricePaise`, `overchargePaise`, `aiSummary`, `aiRiskScore`)
   - `Task`, `AuditEntry`, `CaseMilestone`, `CaseStatusEvent`, `TrackingLink`
   - `SlaPolicy`, `SlaClock`, `HolidayCalendar`, `EscalationPolicy`, `EscalationStep`, `EscalationEvent`, `ExtensionRequest`, `ExtensionAssessment`
   - `Evidence` (AES-256-GCM encrypted at rest + SHA-256), `EvidenceCustodyLog`, `EvidenceAnalysis`
4. **Authority Routing**:
   - `AuthorityRegistry` (13 configured categories, `integrationMode`: `MANUAL_REFERRAL` vs `WEBHOOK`)
   - `AuthorityReferral` (`PENDING_APPROVAL`, `SENT`, `MANUAL_REQUIRED`, `ACKNOWLEDGED`)
5. **Autonomous AI Workforce**:
   - `AIEmployee`, `AIAgentPermission`, `AIAgentConversation`, `AIAgentMessage`, `AIAgentTask`, `AIAgentExecution`, `AIAgentToolCall`, `AIAgentMemory`, `AIAgentApproval`, `AIAgentEvent`

## Migrations
Latest migration: `20261222050140_add_ai_workforce_domains_authorities` (additive and data-preserving).
