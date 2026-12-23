-- CreateTable
CREATE TABLE "CaseMilestone" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "domainSlug" TEXT NOT NULL DEFAULT 'sre-operations',
    "caseTypeKey" TEXT NOT NULL DEFAULT 'incident',
    "key" TEXT NOT NULL,
    "label" TEXT NOT NULL,
    "descriptionPlain" TEXT NOT NULL,
    "sortOrder" INTEGER NOT NULL,
    "slaSharePercent" INTEGER NOT NULL DEFAULT 0,
    "isTerminal" BOOLEAN NOT NULL DEFAULT false
);

-- CreateTable
CREATE TABLE "CaseStatusEvent" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "incidentId" TEXT NOT NULL,
    "milestoneKey" TEXT NOT NULL,
    "milestoneLabel" TEXT NOT NULL,
    "actorId" TEXT,
    "actorName" TEXT NOT NULL DEFAULT 'SYSTEM',
    "actorRole" TEXT NOT NULL DEFAULT 'SYSTEM',
    "note" TEXT NOT NULL,
    "visibility" TEXT NOT NULL DEFAULT 'PUBLIC',
    "metadataJson" TEXT NOT NULL DEFAULT '{}',
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT "CaseStatusEvent_incidentId_fkey" FOREIGN KEY ("incidentId") REFERENCES "Incident" ("id") ON DELETE CASCADE ON UPDATE CASCADE
);

-- CreateTable
CREATE TABLE "TrackingLink" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "incidentId" TEXT NOT NULL,
    "tokenHash" TEXT NOT NULL,
    "scope" TEXT NOT NULL DEFAULT 'PUBLIC',
    "expiresAt" DATETIME NOT NULL,
    "revokedAt" DATETIME,
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT "TrackingLink_incidentId_fkey" FOREIGN KEY ("incidentId") REFERENCES "Incident" ("id") ON DELETE CASCADE ON UPDATE CASCADE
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
    "caseTypeKey" TEXT NOT NULL DEFAULT 'incident',
    "isAnonymous" BOOLEAN NOT NULL DEFAULT false,
    "anonymousSecretHash" TEXT,
    "isSensitive" BOOLEAN NOT NULL DEFAULT false,
    "estimatedCompletionAt" DATETIME,
    "slaStatus" TEXT NOT NULL DEFAULT 'ON_TRACK',
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "updatedAt" DATETIME NOT NULL,
    CONSTRAINT "Incident_assignedUserId_fkey" FOREIGN KEY ("assignedUserId") REFERENCES "User" ("id") ON DELETE SET NULL ON UPDATE CASCADE,
    CONSTRAINT "Incident_acknowledgedById_fkey" FOREIGN KEY ("acknowledgedById") REFERENCES "User" ("id") ON DELETE SET NULL ON UPDATE CASCADE,
    CONSTRAINT "Incident_parentIncidentId_fkey" FOREIGN KEY ("parentIncidentId") REFERENCES "Incident" ("id") ON DELETE SET NULL ON UPDATE CASCADE
);
INSERT INTO "new_Incident" ("acknowledgedAt", "acknowledgedById", "affectedService", "affectedServices", "assignedTeam", "assignedUserId", "category", "createdAt", "customerImpact", "description", "environment", "escalationLevel", "externalTicket", "fingerprint", "id", "isOverdue", "lastEscalatedAt", "leadResponder", "occurrenceCount", "parentIncidentId", "priority", "reportedBy", "resolvedAt", "rootCause", "rootCauseSummary", "slaAckDeadline", "slaBreachNotified", "slaDeadline", "slaTargetHours", "slaWarning50Sent", "slaWarning80Sent", "source", "status", "suggestedStatus", "tags", "title", "updatedAt") SELECT "acknowledgedAt", "acknowledgedById", "affectedService", "affectedServices", "assignedTeam", "assignedUserId", "category", "createdAt", "customerImpact", "description", "environment", "escalationLevel", "externalTicket", "fingerprint", "id", "isOverdue", "lastEscalatedAt", "leadResponder", "occurrenceCount", "parentIncidentId", "priority", "reportedBy", "resolvedAt", "rootCause", "rootCauseSummary", "slaAckDeadline", "slaBreachNotified", "slaDeadline", "slaTargetHours", "slaWarning50Sent", "slaWarning80Sent", "source", "status", "suggestedStatus", "tags", "title", "updatedAt" FROM "Incident";
DROP TABLE "Incident";
ALTER TABLE "new_Incident" RENAME TO "Incident";
CREATE UNIQUE INDEX "Incident_trackingCode_key" ON "Incident"("trackingCode");
CREATE INDEX "Incident_status_idx" ON "Incident"("status");
CREATE INDEX "Incident_priority_idx" ON "Incident"("priority");
CREATE INDEX "Incident_slaDeadline_idx" ON "Incident"("slaDeadline");
CREATE INDEX "Incident_assignedUserId_idx" ON "Incident"("assignedUserId");
CREATE INDEX "Incident_assignedTeam_idx" ON "Incident"("assignedTeam");
CREATE INDEX "Incident_fingerprint_idx" ON "Incident"("fingerprint");
CREATE INDEX "Incident_parentIncidentId_idx" ON "Incident"("parentIncidentId");
CREATE INDEX "Incident_acknowledgedAt_idx" ON "Incident"("acknowledgedAt");
CREATE INDEX "Incident_trackingCode_idx" ON "Incident"("trackingCode");
CREATE INDEX "Incident_domainSlug_caseTypeKey_idx" ON "Incident"("domainSlug", "caseTypeKey");
PRAGMA foreign_keys=ON;
PRAGMA defer_foreign_keys=OFF;

-- CreateIndex
CREATE INDEX "CaseMilestone_domainSlug_caseTypeKey_sortOrder_idx" ON "CaseMilestone"("domainSlug", "caseTypeKey", "sortOrder");

-- CreateIndex
CREATE UNIQUE INDEX "CaseMilestone_domainSlug_caseTypeKey_key_key" ON "CaseMilestone"("domainSlug", "caseTypeKey", "key");

-- CreateIndex
CREATE INDEX "CaseStatusEvent_incidentId_visibility_createdAt_idx" ON "CaseStatusEvent"("incidentId", "visibility", "createdAt");

-- CreateIndex
CREATE INDEX "CaseStatusEvent_incidentId_createdAt_idx" ON "CaseStatusEvent"("incidentId", "createdAt");

-- CreateIndex
CREATE UNIQUE INDEX "TrackingLink_tokenHash_key" ON "TrackingLink"("tokenHash");

-- CreateIndex
CREATE INDEX "TrackingLink_incidentId_idx" ON "TrackingLink"("incidentId");
