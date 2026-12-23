-- CreateTable
CREATE TABLE "Domain" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "slug" TEXT NOT NULL,
    "name" TEXT NOT NULL,
    "category" TEXT NOT NULL,
    "organizationName" TEXT NOT NULL,
    "description" TEXT NOT NULL,
    "ownershipInfo" TEXT,
    "contactName" TEXT NOT NULL,
    "contactEmail" TEXT NOT NULL,
    "contactPhone" TEXT,
    "address" TEXT,
    "locationLat" REAL,
    "locationLng" REAL,
    "responsibleDept" TEXT NOT NULL DEFAULT 'Operations',
    "status" TEXT NOT NULL DEFAULT 'APPROVED',
    "isBuiltIn" BOOLEAN NOT NULL DEFAULT false,
    "approvedById" TEXT,
    "approvedByName" TEXT,
    "approvedAt" DATETIME,
    "decisionReason" TEXT,
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "updatedAt" DATETIME NOT NULL
);

-- CreateTable
CREATE TABLE "DomainAlias" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "domainId" TEXT NOT NULL,
    "alias" TEXT NOT NULL,
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT "DomainAlias_domainId_fkey" FOREIGN KEY ("domainId") REFERENCES "Domain" ("id") ON DELETE CASCADE ON UPDATE CASCADE
);

-- CreateTable
CREATE TABLE "DomainApplication" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "domainName" TEXT NOT NULL,
    "requestedSlug" TEXT NOT NULL,
    "category" TEXT NOT NULL,
    "organizationName" TEXT NOT NULL,
    "description" TEXT NOT NULL,
    "ownershipInfo" TEXT,
    "contactName" TEXT NOT NULL,
    "contactEmail" TEXT NOT NULL,
    "contactPhone" TEXT,
    "address" TEXT,
    "locationLat" REAL,
    "locationLng" REAL,
    "supportingDocsJson" TEXT NOT NULL DEFAULT '[]',
    "purpose" TEXT NOT NULL,
    "responsibleDept" TEXT NOT NULL DEFAULT 'Compliance & Risk',
    "categoriesJson" TEXT NOT NULL DEFAULT '[]',
    "status" TEXT NOT NULL DEFAULT 'PENDING_REVIEW',
    "submittedById" TEXT,
    "submittedByName" TEXT NOT NULL,
    "reviewedById" TEXT,
    "reviewedByName" TEXT,
    "decisionReason" TEXT,
    "reviewedAt" DATETIME,
    "domainId" TEXT,
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "updatedAt" DATETIME NOT NULL,
    CONSTRAINT "DomainApplication_domainId_fkey" FOREIGN KEY ("domainId") REFERENCES "Domain" ("id") ON DELETE SET NULL ON UPDATE CASCADE
);

-- CreateTable
CREATE TABLE "DomainCategoryConfiguration" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "domainId" TEXT NOT NULL,
    "key" TEXT NOT NULL,
    "name" TEXT NOT NULL,
    "description" TEXT NOT NULL,
    "defaultPriority" TEXT NOT NULL DEFAULT 'P3_Medium',
    "responsibleDept" TEXT NOT NULL DEFAULT 'Operations',
    "authorityCategory" TEXT,
    "slaHours" INTEGER NOT NULL DEFAULT 24,
    "evidenceRequired" BOOLEAN NOT NULL DEFAULT false,
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT "DomainCategoryConfiguration_domainId_fkey" FOREIGN KEY ("domainId") REFERENCES "Domain" ("id") ON DELETE CASCADE ON UPDATE CASCADE
);

-- CreateTable
CREATE TABLE "AuthorityRegistry" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "code" TEXT NOT NULL,
    "name" TEXT NOT NULL,
    "category" TEXT NOT NULL,
    "jurisdiction" TEXT NOT NULL,
    "geoCoverage" TEXT NOT NULL,
    "acceptedCategories" TEXT NOT NULL DEFAULT '[]',
    "contactEmail" TEXT,
    "contactPhone" TEXT,
    "portalUrl" TEXT,
    "verifiedOfficial" BOOLEAN NOT NULL DEFAULT false,
    "integrationMode" TEXT NOT NULL DEFAULT 'MANUAL_REFERRAL',
    "escalationContact" TEXT,
    "active" BOOLEAN NOT NULL DEFAULT true,
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "updatedAt" DATETIME NOT NULL
);

-- CreateTable
CREATE TABLE "AuthorityReferral" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "incidentId" TEXT NOT NULL,
    "authorityId" TEXT NOT NULL,
    "roleType" TEXT NOT NULL DEFAULT 'PRIMARY',
    "recommendedReason" TEXT NOT NULL,
    "evidenceSummary" TEXT,
    "calculationJson" TEXT,
    "status" TEXT NOT NULL DEFAULT 'PENDING_APPROVAL',
    "requiresApproval" BOOLEAN NOT NULL DEFAULT true,
    "approvedById" TEXT,
    "approvedByName" TEXT,
    "approvedAt" DATETIME,
    "externalRefCode" TEXT,
    "deliveryNote" TEXT,
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "updatedAt" DATETIME NOT NULL,
    CONSTRAINT "AuthorityReferral_incidentId_fkey" FOREIGN KEY ("incidentId") REFERENCES "Incident" ("id") ON DELETE CASCADE ON UPDATE CASCADE,
    CONSTRAINT "AuthorityReferral_authorityId_fkey" FOREIGN KEY ("authorityId") REFERENCES "AuthorityRegistry" ("id") ON DELETE CASCADE ON UPDATE CASCADE
);

-- CreateTable
CREATE TABLE "AIEmployee" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "code" TEXT NOT NULL,
    "name" TEXT NOT NULL,
    "avatar" TEXT NOT NULL DEFAULT 'AI',
    "designation" TEXT NOT NULL,
    "department" TEXT NOT NULL,
    "domainSlug" TEXT NOT NULL DEFAULT 'all',
    "description" TEXT NOT NULL,
    "expertiseJson" TEXT NOT NULL DEFAULT '[]',
    "personality" TEXT NOT NULL DEFAULT 'Analytical, transparent, policy-compliant',
    "systemInstructions" TEXT NOT NULL,
    "modelProvider" TEXT NOT NULL DEFAULT 'auto',
    "modelName" TEXT NOT NULL DEFAULT 'claude-sonnet-4-20250514',
    "status" TEXT NOT NULL DEFAULT 'AVAILABLE',
    "isActive" BOOLEAN NOT NULL DEFAULT true,
    "maxIterations" INTEGER NOT NULL DEFAULT 6,
    "maxToolCalls" INTEGER NOT NULL DEFAULT 10,
    "maxExecutionSecs" INTEGER NOT NULL DEFAULT 60,
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "updatedAt" DATETIME NOT NULL
);

-- CreateTable
CREATE TABLE "AIAgentPermission" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "aiEmployeeId" TEXT NOT NULL,
    "toolName" TEXT NOT NULL,
    "domainScope" TEXT NOT NULL DEFAULT '*',
    "requiresApproval" BOOLEAN NOT NULL DEFAULT false,
    "granted" BOOLEAN NOT NULL DEFAULT true,
    "grantedBy" TEXT NOT NULL DEFAULT 'ADMIN',
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT "AIAgentPermission_aiEmployeeId_fkey" FOREIGN KEY ("aiEmployeeId") REFERENCES "AIEmployee" ("id") ON DELETE CASCADE ON UPDATE CASCADE
);

-- CreateTable
CREATE TABLE "AIAgentConversation" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "aiEmployeeId" TEXT NOT NULL,
    "userId" TEXT NOT NULL,
    "title" TEXT NOT NULL DEFAULT 'New Conversation',
    "domainSlug" TEXT,
    "incidentId" TEXT,
    "summary" TEXT,
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "updatedAt" DATETIME NOT NULL,
    CONSTRAINT "AIAgentConversation_aiEmployeeId_fkey" FOREIGN KEY ("aiEmployeeId") REFERENCES "AIEmployee" ("id") ON DELETE CASCADE ON UPDATE CASCADE
);

-- CreateTable
CREATE TABLE "AIAgentMessage" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "conversationId" TEXT NOT NULL,
    "role" TEXT NOT NULL,
    "content" TEXT NOT NULL,
    "metadataJson" TEXT,
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT "AIAgentMessage_conversationId_fkey" FOREIGN KEY ("conversationId") REFERENCES "AIAgentConversation" ("id") ON DELETE CASCADE ON UPDATE CASCADE
);

-- CreateTable
CREATE TABLE "AIAgentTask" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "aiEmployeeId" TEXT NOT NULL,
    "parentTaskId" TEXT,
    "delegatedByEmpId" TEXT,
    "requestedById" TEXT,
    "requestedByName" TEXT NOT NULL DEFAULT 'SYSTEM',
    "conversationId" TEXT,
    "incidentId" TEXT,
    "domainSlug" TEXT,
    "title" TEXT NOT NULL,
    "objective" TEXT NOT NULL,
    "inputJson" TEXT NOT NULL DEFAULT '{}',
    "priority" INTEGER NOT NULL DEFAULT 5,
    "depth" INTEGER NOT NULL DEFAULT 0,
    "status" TEXT NOT NULL DEFAULT 'QUEUED',
    "attempts" INTEGER NOT NULL DEFAULT 0,
    "maxAttempts" INTEGER NOT NULL DEFAULT 3,
    "leaseOwner" TEXT,
    "leaseExpiresAt" DATETIME,
    "idempotencyKey" TEXT,
    "resultSummary" TEXT,
    "resultJson" TEXT,
    "errorMessage" TEXT,
    "completedAt" DATETIME,
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "updatedAt" DATETIME NOT NULL,
    CONSTRAINT "AIAgentTask_aiEmployeeId_fkey" FOREIGN KEY ("aiEmployeeId") REFERENCES "AIEmployee" ("id") ON DELETE CASCADE ON UPDATE CASCADE,
    CONSTRAINT "AIAgentTask_incidentId_fkey" FOREIGN KEY ("incidentId") REFERENCES "Incident" ("id") ON DELETE SET NULL ON UPDATE CASCADE,
    CONSTRAINT "AIAgentTask_parentTaskId_fkey" FOREIGN KEY ("parentTaskId") REFERENCES "AIAgentTask" ("id") ON DELETE SET NULL ON UPDATE CASCADE
);

-- CreateTable
CREATE TABLE "AIAgentExecution" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "taskId" TEXT NOT NULL,
    "aiEmployeeId" TEXT NOT NULL,
    "requestedById" TEXT,
    "conversationId" TEXT,
    "domainSlug" TEXT,
    "state" TEXT NOT NULL DEFAULT 'QUEUED',
    "planJson" TEXT,
    "iterationCount" INTEGER NOT NULL DEFAULT 0,
    "toolCallCount" INTEGER NOT NULL DEFAULT 0,
    "tokensUsed" INTEGER NOT NULL DEFAULT 0,
    "providerUsed" TEXT NOT NULL DEFAULT 'fallback',
    "resultText" TEXT,
    "errorDetails" TEXT,
    "startedAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "endedAt" DATETIME,
    CONSTRAINT "AIAgentExecution_taskId_fkey" FOREIGN KEY ("taskId") REFERENCES "AIAgentTask" ("id") ON DELETE CASCADE ON UPDATE CASCADE,
    CONSTRAINT "AIAgentExecution_aiEmployeeId_fkey" FOREIGN KEY ("aiEmployeeId") REFERENCES "AIEmployee" ("id") ON DELETE CASCADE ON UPDATE CASCADE
);

-- CreateTable
CREATE TABLE "AIAgentToolCall" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "executionId" TEXT NOT NULL,
    "aiEmployeeId" TEXT NOT NULL,
    "toolName" TEXT NOT NULL,
    "argumentsJson" TEXT NOT NULL DEFAULT '{}',
    "status" TEXT NOT NULL DEFAULT 'EXECUTED',
    "resultJson" TEXT,
    "errorMessage" TEXT,
    "durationMs" INTEGER NOT NULL DEFAULT 0,
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT "AIAgentToolCall_executionId_fkey" FOREIGN KEY ("executionId") REFERENCES "AIAgentExecution" ("id") ON DELETE CASCADE ON UPDATE CASCADE,
    CONSTRAINT "AIAgentToolCall_aiEmployeeId_fkey" FOREIGN KEY ("aiEmployeeId") REFERENCES "AIEmployee" ("id") ON DELETE CASCADE ON UPDATE CASCADE
);

-- CreateTable
CREATE TABLE "AIAgentMemory" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "aiEmployeeId" TEXT,
    "layer" TEXT NOT NULL,
    "domainSlug" TEXT NOT NULL DEFAULT '*',
    "refId" TEXT,
    "title" TEXT NOT NULL,
    "content" TEXT NOT NULL,
    "sourceRef" TEXT,
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "updatedAt" DATETIME NOT NULL,
    CONSTRAINT "AIAgentMemory_aiEmployeeId_fkey" FOREIGN KEY ("aiEmployeeId") REFERENCES "AIEmployee" ("id") ON DELETE CASCADE ON UPDATE CASCADE
);

-- CreateTable
CREATE TABLE "AIAgentApproval" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "aiEmployeeId" TEXT NOT NULL,
    "executionId" TEXT NOT NULL,
    "requestedByUserId" TEXT,
    "toolName" TEXT NOT NULL,
    "operationSummary" TEXT NOT NULL,
    "argumentsJson" TEXT NOT NULL DEFAULT '{}',
    "riskLevel" TEXT NOT NULL DEFAULT 'HIGH',
    "reason" TEXT NOT NULL,
    "status" TEXT NOT NULL DEFAULT 'PENDING',
    "reviewerId" TEXT,
    "reviewerName" TEXT,
    "decisionNote" TEXT,
    "decidedAt" DATETIME,
    "expiresAt" DATETIME NOT NULL,
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT "AIAgentApproval_aiEmployeeId_fkey" FOREIGN KEY ("aiEmployeeId") REFERENCES "AIEmployee" ("id") ON DELETE CASCADE ON UPDATE CASCADE,
    CONSTRAINT "AIAgentApproval_executionId_fkey" FOREIGN KEY ("executionId") REFERENCES "AIAgentExecution" ("id") ON DELETE CASCADE ON UPDATE CASCADE
);

-- CreateTable
CREATE TABLE "AIAgentEvent" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "eventType" TEXT NOT NULL,
    "aiEmployeeId" TEXT,
    "actorName" TEXT NOT NULL DEFAULT 'SYSTEM',
    "domainSlug" TEXT,
    "incidentId" TEXT,
    "taskId" TEXT,
    "visibility" TEXT NOT NULL DEFAULT 'INTERNAL',
    "correlationId" TEXT,
    "summary" TEXT NOT NULL,
    "payloadJson" TEXT NOT NULL DEFAULT '{}',
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT "AIAgentEvent_aiEmployeeId_fkey" FOREIGN KEY ("aiEmployeeId") REFERENCES "AIEmployee" ("id") ON DELETE SET NULL ON UPDATE CASCADE
);

-- RedefineTables
PRAGMA defer_foreign_keys=ON;
PRAGMA foreign_keys=OFF;
CREATE TABLE "new_Incident" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "title" TEXT NOT NULL,
    "description" TEXT NOT NULL,
    "status" TEXT NOT NULL DEFAULT 'Open',
    "priority" TEXT NOT NULL DEFAULT 'P3_Medium',
    "category" TEXT NOT NULL DEFAULT 'Application',
    "assignedTeam" TEXT NOT NULL,
    "assignedUserId" TEXT,
    "leadResponder" TEXT NOT NULL DEFAULT 'Unassigned',
    "reportedBy" TEXT NOT NULL DEFAULT 'Operations Console',
    "source" TEXT NOT NULL DEFAULT 'Manual',
    "affectedService" TEXT NOT NULL,
    "affectedServices" TEXT NOT NULL DEFAULT '[]',
    "environment" TEXT NOT NULL DEFAULT 'Production',
    "customerImpact" BOOLEAN NOT NULL DEFAULT true,
    "slaTargetHours" INTEGER NOT NULL DEFAULT 4,
    "slaAckDeadline" DATETIME,
    "slaDeadline" DATETIME NOT NULL,
    "slaWarning50Sent" BOOLEAN NOT NULL DEFAULT false,
    "slaWarning80Sent" BOOLEAN NOT NULL DEFAULT false,
    "slaBreachNotified" BOOLEAN NOT NULL DEFAULT false,
    "acknowledgedAt" DATETIME,
    "acknowledgedById" TEXT,
    "escalationLevel" INTEGER NOT NULL DEFAULT 0,
    "lastEscalatedAt" DATETIME,
    "suggestedStatus" TEXT,
    "fingerprint" TEXT,
    "parentIncidentId" TEXT,
    "occurrenceCount" INTEGER NOT NULL DEFAULT 1,
    "resolvedAt" DATETIME,
    "isOverdue" BOOLEAN NOT NULL DEFAULT false,
    "rootCause" TEXT,
    "rootCauseSummary" TEXT,
    "externalTicket" TEXT,
    "tags" TEXT,
    "trackingCode" TEXT,
    "domainSlug" TEXT NOT NULL DEFAULT 'sre-operations',
    "domainId" TEXT,
    "caseTypeKey" TEXT NOT NULL DEFAULT 'incident',
    "productName" TEXT,
    "mrpPaise" INTEGER,
    "sellingPricePaise" INTEGER,
    "overchargePaise" INTEGER,
    "aiSummary" TEXT,
    "aiRiskScore" INTEGER,
    "isAnonymous" BOOLEAN NOT NULL DEFAULT false,
    "anonymousSecretHash" TEXT,
    "isSensitive" BOOLEAN NOT NULL DEFAULT false,
    "estimatedCompletionAt" DATETIME,
    "slaStatus" TEXT NOT NULL DEFAULT 'ON_TRACK',
    "nextDeadlineAt" DATETIME,
    "isEmergency" BOOLEAN NOT NULL DEFAULT false,
    "extensionCount" INTEGER NOT NULL DEFAULT 0,
    "totalExtendedDays" INTEGER NOT NULL DEFAULT 0,
    "locationAddress" TEXT,
    "locationLat" REAL,
    "locationLng" REAL,
    "reporterEmail" TEXT,
    "reporterPhone" TEXT,
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "updatedAt" DATETIME NOT NULL,
    CONSTRAINT "Incident_assignedUserId_fkey" FOREIGN KEY ("assignedUserId") REFERENCES "User" ("id") ON DELETE SET NULL ON UPDATE CASCADE,
    CONSTRAINT "Incident_acknowledgedById_fkey" FOREIGN KEY ("acknowledgedById") REFERENCES "User" ("id") ON DELETE SET NULL ON UPDATE CASCADE,
    CONSTRAINT "Incident_parentIncidentId_fkey" FOREIGN KEY ("parentIncidentId") REFERENCES "Incident" ("id") ON DELETE SET NULL ON UPDATE CASCADE,
    CONSTRAINT "Incident_domainId_fkey" FOREIGN KEY ("domainId") REFERENCES "Domain" ("id") ON DELETE SET NULL ON UPDATE CASCADE
);
INSERT INTO "new_Incident" ("acknowledgedAt", "acknowledgedById", "affectedService", "affectedServices", "anonymousSecretHash", "assignedTeam", "assignedUserId", "caseTypeKey", "category", "createdAt", "customerImpact", "description", "domainSlug", "environment", "escalationLevel", "estimatedCompletionAt", "extensionCount", "externalTicket", "fingerprint", "id", "isAnonymous", "isEmergency", "isOverdue", "isSensitive", "lastEscalatedAt", "leadResponder", "locationAddress", "locationLat", "locationLng", "nextDeadlineAt", "occurrenceCount", "parentIncidentId", "priority", "reportedBy", "reporterEmail", "reporterPhone", "resolvedAt", "rootCause", "rootCauseSummary", "slaAckDeadline", "slaBreachNotified", "slaDeadline", "slaStatus", "slaTargetHours", "slaWarning50Sent", "slaWarning80Sent", "source", "status", "suggestedStatus", "tags", "title", "totalExtendedDays", "trackingCode", "updatedAt") SELECT "acknowledgedAt", "acknowledgedById", "affectedService", "affectedServices", "anonymousSecretHash", "assignedTeam", "assignedUserId", "caseTypeKey", "category", "createdAt", "customerImpact", "description", "domainSlug", "environment", "escalationLevel", "estimatedCompletionAt", "extensionCount", "externalTicket", "fingerprint", "id", "isAnonymous", "isEmergency", "isOverdue", "isSensitive", "lastEscalatedAt", "leadResponder", "locationAddress", "locationLat", "locationLng", "nextDeadlineAt", "occurrenceCount", "parentIncidentId", "priority", "reportedBy", "reporterEmail", "reporterPhone", "resolvedAt", "rootCause", "rootCauseSummary", "slaAckDeadline", "slaBreachNotified", "slaDeadline", "slaStatus", "slaTargetHours", "slaWarning50Sent", "slaWarning80Sent", "source", "status", "suggestedStatus", "tags", "title", "totalExtendedDays", "trackingCode", "updatedAt" FROM "Incident";
DROP TABLE "Incident";
ALTER TABLE "new_Incident" RENAME TO "Incident";
CREATE UNIQUE INDEX "Incident_trackingCode_key" ON "Incident"("trackingCode");
CREATE INDEX "Incident_status_idx" ON "Incident"("status");
CREATE INDEX "Incident_priority_idx" ON "Incident"("priority");
CREATE INDEX "Incident_slaDeadline_idx" ON "Incident"("slaDeadline");
CREATE INDEX "Incident_status_nextDeadlineAt_idx" ON "Incident"("status", "nextDeadlineAt");
CREATE INDEX "Incident_isEmergency_status_idx" ON "Incident"("isEmergency", "status");
CREATE INDEX "Incident_assignedUserId_idx" ON "Incident"("assignedUserId");
CREATE INDEX "Incident_assignedTeam_idx" ON "Incident"("assignedTeam");
CREATE INDEX "Incident_fingerprint_idx" ON "Incident"("fingerprint");
CREATE INDEX "Incident_parentIncidentId_idx" ON "Incident"("parentIncidentId");
CREATE INDEX "Incident_acknowledgedAt_idx" ON "Incident"("acknowledgedAt");
CREATE INDEX "Incident_trackingCode_idx" ON "Incident"("trackingCode");
CREATE INDEX "Incident_domainSlug_caseTypeKey_idx" ON "Incident"("domainSlug", "caseTypeKey");
CREATE INDEX "Incident_domainId_idx" ON "Incident"("domainId");
PRAGMA foreign_keys=ON;
PRAGMA defer_foreign_keys=OFF;

-- CreateIndex
CREATE UNIQUE INDEX "Domain_slug_key" ON "Domain"("slug");

-- CreateIndex
CREATE INDEX "Domain_status_name_idx" ON "Domain"("status", "name");

-- CreateIndex
CREATE INDEX "Domain_category_idx" ON "Domain"("category");

-- CreateIndex
CREATE INDEX "DomainAlias_alias_idx" ON "DomainAlias"("alias");

-- CreateIndex
CREATE UNIQUE INDEX "DomainAlias_domainId_alias_key" ON "DomainAlias"("domainId", "alias");

-- CreateIndex
CREATE INDEX "DomainApplication_status_createdAt_idx" ON "DomainApplication"("status", "createdAt");

-- CreateIndex
CREATE INDEX "DomainApplication_requestedSlug_idx" ON "DomainApplication"("requestedSlug");

-- CreateIndex
CREATE INDEX "DomainCategoryConfiguration_domainId_idx" ON "DomainCategoryConfiguration"("domainId");

-- CreateIndex
CREATE UNIQUE INDEX "DomainCategoryConfiguration_domainId_key_key" ON "DomainCategoryConfiguration"("domainId", "key");

-- CreateIndex
CREATE UNIQUE INDEX "AuthorityRegistry_code_key" ON "AuthorityRegistry"("code");

-- CreateIndex
CREATE INDEX "AuthorityRegistry_category_active_idx" ON "AuthorityRegistry"("category", "active");

-- CreateIndex
CREATE INDEX "AuthorityReferral_incidentId_status_idx" ON "AuthorityReferral"("incidentId", "status");

-- CreateIndex
CREATE INDEX "AuthorityReferral_authorityId_status_idx" ON "AuthorityReferral"("authorityId", "status");

-- CreateIndex
CREATE UNIQUE INDEX "AIEmployee_code_key" ON "AIEmployee"("code");

-- CreateIndex
CREATE INDEX "AIEmployee_status_isActive_idx" ON "AIEmployee"("status", "isActive");

-- CreateIndex
CREATE INDEX "AIEmployee_department_idx" ON "AIEmployee"("department");

-- CreateIndex
CREATE INDEX "AIAgentPermission_aiEmployeeId_idx" ON "AIAgentPermission"("aiEmployeeId");

-- CreateIndex
CREATE UNIQUE INDEX "AIAgentPermission_aiEmployeeId_toolName_key" ON "AIAgentPermission"("aiEmployeeId", "toolName");

-- CreateIndex
CREATE INDEX "AIAgentConversation_aiEmployeeId_userId_updatedAt_idx" ON "AIAgentConversation"("aiEmployeeId", "userId", "updatedAt");

-- CreateIndex
CREATE INDEX "AIAgentMessage_conversationId_createdAt_idx" ON "AIAgentMessage"("conversationId", "createdAt");

-- CreateIndex
CREATE UNIQUE INDEX "AIAgentTask_idempotencyKey_key" ON "AIAgentTask"("idempotencyKey");

-- CreateIndex
CREATE INDEX "AIAgentTask_status_priority_createdAt_idx" ON "AIAgentTask"("status", "priority", "createdAt");

-- CreateIndex
CREATE INDEX "AIAgentTask_aiEmployeeId_status_idx" ON "AIAgentTask"("aiEmployeeId", "status");

-- CreateIndex
CREATE INDEX "AIAgentTask_leaseExpiresAt_idx" ON "AIAgentTask"("leaseExpiresAt");

-- CreateIndex
CREATE INDEX "AIAgentExecution_aiEmployeeId_state_idx" ON "AIAgentExecution"("aiEmployeeId", "state");

-- CreateIndex
CREATE INDEX "AIAgentExecution_taskId_idx" ON "AIAgentExecution"("taskId");

-- CreateIndex
CREATE INDEX "AIAgentToolCall_executionId_createdAt_idx" ON "AIAgentToolCall"("executionId", "createdAt");

-- CreateIndex
CREATE INDEX "AIAgentToolCall_aiEmployeeId_toolName_idx" ON "AIAgentToolCall"("aiEmployeeId", "toolName");

-- CreateIndex
CREATE INDEX "AIAgentMemory_layer_domainSlug_idx" ON "AIAgentMemory"("layer", "domainSlug");

-- CreateIndex
CREATE INDEX "AIAgentMemory_aiEmployeeId_layer_idx" ON "AIAgentMemory"("aiEmployeeId", "layer");

-- CreateIndex
CREATE INDEX "AIAgentApproval_status_createdAt_idx" ON "AIAgentApproval"("status", "createdAt");

-- CreateIndex
CREATE INDEX "AIAgentApproval_executionId_idx" ON "AIAgentApproval"("executionId");

-- CreateIndex
CREATE INDEX "AIAgentEvent_createdAt_idx" ON "AIAgentEvent"("createdAt");

-- CreateIndex
CREATE INDEX "AIAgentEvent_eventType_createdAt_idx" ON "AIAgentEvent"("eventType", "createdAt");

-- CreateIndex
CREATE INDEX "AIAgentEvent_aiEmployeeId_createdAt_idx" ON "AIAgentEvent"("aiEmployeeId", "createdAt");
