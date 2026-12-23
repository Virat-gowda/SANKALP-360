-- CreateTable
CREATE TABLE "OnCallSchedule" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "teamName" TEXT NOT NULL,
    "rotationType" TEXT NOT NULL DEFAULT 'daily',
    "timezone" TEXT NOT NULL DEFAULT 'UTC',
    "participantsJson" TEXT NOT NULL DEFAULT '[]',
    "rotationStart" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "active" BOOLEAN NOT NULL DEFAULT true,
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "updatedAt" DATETIME NOT NULL
);

-- CreateTable
CREATE TABLE "OnCallShift" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "scheduleId" TEXT NOT NULL,
    "userId" TEXT,
    "userName" TEXT NOT NULL,
    "startAt" DATETIME NOT NULL,
    "endAt" DATETIME NOT NULL,
    "isOverride" BOOLEAN NOT NULL DEFAULT false,
    "reason" TEXT,
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT "OnCallShift_scheduleId_fkey" FOREIGN KEY ("scheduleId") REFERENCES "OnCallSchedule" ("id") ON DELETE CASCADE ON UPDATE CASCADE
);

-- CreateTable
CREATE TABLE "EscalationPolicy" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "name" TEXT NOT NULL,
    "teamName" TEXT NOT NULL,
    "enabled" BOOLEAN NOT NULL DEFAULT true,
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "updatedAt" DATETIME NOT NULL
);

-- CreateTable
CREATE TABLE "EscalationStep" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "policyId" TEXT NOT NULL,
    "level" INTEGER NOT NULL,
    "delayMinutes" INTEGER NOT NULL,
    "targetRole" TEXT NOT NULL,
    "targetName" TEXT NOT NULL,
    "channel" TEXT NOT NULL DEFAULT 'IN_APP',
    CONSTRAINT "EscalationStep_policyId_fkey" FOREIGN KEY ("policyId") REFERENCES "EscalationPolicy" ("id") ON DELETE CASCADE ON UPDATE CASCADE
);

-- CreateTable
CREATE TABLE "SlaPolicy" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "priority" TEXT NOT NULL,
    "ackMinutes" INTEGER NOT NULL,
    "resolveMinutes" INTEGER NOT NULL,
    "warn50Enabled" BOOLEAN NOT NULL DEFAULT true,
    "warn80Enabled" BOOLEAN NOT NULL DEFAULT true,
    "updatedAt" DATETIME NOT NULL
);

-- CreateTable
CREATE TABLE "Runbook" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "name" TEXT NOT NULL,
    "category" TEXT,
    "servicePattern" TEXT,
    "description" TEXT,
    "enabled" BOOLEAN NOT NULL DEFAULT true,
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "updatedAt" DATETIME NOT NULL
);

-- CreateTable
CREATE TABLE "RunbookTask" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "runbookId" TEXT NOT NULL,
    "title" TEXT NOT NULL,
    "description" TEXT,
    "sortOrder" INTEGER NOT NULL DEFAULT 0,
    "dueOffsetMinutes" INTEGER NOT NULL DEFAULT 30,
    CONSTRAINT "RunbookTask_runbookId_fkey" FOREIGN KEY ("runbookId") REFERENCES "Runbook" ("id") ON DELETE CASCADE ON UPDATE CASCADE
);

-- CreateTable
CREATE TABLE "AutomationRule" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "key" TEXT NOT NULL,
    "name" TEXT NOT NULL,
    "description" TEXT NOT NULL,
    "ruleType" TEXT NOT NULL,
    "enabled" BOOLEAN NOT NULL DEFAULT true,
    "configJson" TEXT NOT NULL DEFAULT '{}',
    "priorityOrder" INTEGER NOT NULL DEFAULT 100,
    "updatedAt" DATETIME NOT NULL
);

-- CreateTable
CREATE TABLE "AutomationRun" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "ruleKey" TEXT NOT NULL,
    "incidentId" TEXT,
    "status" TEXT NOT NULL,
    "summary" TEXT NOT NULL,
    "detailsJson" TEXT NOT NULL DEFAULT '{}',
    "idempotencyKey" TEXT,
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT "AutomationRun_incidentId_fkey" FOREIGN KEY ("incidentId") REFERENCES "Incident" ("id") ON DELETE SET NULL ON UPDATE CASCADE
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
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "updatedAt" DATETIME NOT NULL,
    CONSTRAINT "Incident_assignedUserId_fkey" FOREIGN KEY ("assignedUserId") REFERENCES "User" ("id") ON DELETE SET NULL ON UPDATE CASCADE,
    CONSTRAINT "Incident_acknowledgedById_fkey" FOREIGN KEY ("acknowledgedById") REFERENCES "User" ("id") ON DELETE SET NULL ON UPDATE CASCADE,
    CONSTRAINT "Incident_parentIncidentId_fkey" FOREIGN KEY ("parentIncidentId") REFERENCES "Incident" ("id") ON DELETE SET NULL ON UPDATE CASCADE
);
INSERT INTO "new_Incident" ("affectedService", "affectedServices", "assignedTeam", "assignedUserId", "category", "createdAt", "customerImpact", "description", "environment", "externalTicket", "id", "isOverdue", "leadResponder", "priority", "reportedBy", "resolvedAt", "rootCauseSummary", "slaDeadline", "slaTargetHours", "status", "tags", "title", "updatedAt") SELECT "affectedService", "affectedServices", "assignedTeam", "assignedUserId", "category", "createdAt", "customerImpact", "description", "environment", "externalTicket", "id", "isOverdue", "leadResponder", "priority", "reportedBy", "resolvedAt", "rootCauseSummary", "slaDeadline", "slaTargetHours", "status", "tags", "title", "updatedAt" FROM "Incident";
DROP TABLE "Incident";
ALTER TABLE "new_Incident" RENAME TO "Incident";
CREATE INDEX "Incident_status_idx" ON "Incident"("status");
CREATE INDEX "Incident_priority_idx" ON "Incident"("priority");
CREATE INDEX "Incident_slaDeadline_idx" ON "Incident"("slaDeadline");
CREATE INDEX "Incident_assignedUserId_idx" ON "Incident"("assignedUserId");
CREATE INDEX "Incident_assignedTeam_idx" ON "Incident"("assignedTeam");
CREATE INDEX "Incident_fingerprint_idx" ON "Incident"("fingerprint");
CREATE INDEX "Incident_parentIncidentId_idx" ON "Incident"("parentIncidentId");
CREATE INDEX "Incident_acknowledgedAt_idx" ON "Incident"("acknowledgedAt");
PRAGMA foreign_keys=ON;
PRAGMA defer_foreign_keys=OFF;

-- CreateIndex
CREATE UNIQUE INDEX "OnCallSchedule_teamName_key" ON "OnCallSchedule"("teamName");

-- CreateIndex
CREATE INDEX "OnCallShift_scheduleId_startAt_endAt_idx" ON "OnCallShift"("scheduleId", "startAt", "endAt");

-- CreateIndex
CREATE UNIQUE INDEX "EscalationPolicy_name_key" ON "EscalationPolicy"("name");

-- CreateIndex
CREATE UNIQUE INDEX "EscalationPolicy_teamName_key" ON "EscalationPolicy"("teamName");

-- CreateIndex
CREATE UNIQUE INDEX "EscalationStep_policyId_level_key" ON "EscalationStep"("policyId", "level");

-- CreateIndex
CREATE UNIQUE INDEX "SlaPolicy_priority_key" ON "SlaPolicy"("priority");

-- CreateIndex
CREATE UNIQUE INDEX "Runbook_name_key" ON "Runbook"("name");

-- CreateIndex
CREATE INDEX "RunbookTask_runbookId_sortOrder_idx" ON "RunbookTask"("runbookId", "sortOrder");

-- CreateIndex
CREATE UNIQUE INDEX "AutomationRule_key_key" ON "AutomationRule"("key");

-- CreateIndex
CREATE UNIQUE INDEX "AutomationRun_idempotencyKey_key" ON "AutomationRun"("idempotencyKey");

-- CreateIndex
CREATE INDEX "AutomationRun_ruleKey_idx" ON "AutomationRun"("ruleKey");

-- CreateIndex
CREATE INDEX "AutomationRun_incidentId_idx" ON "AutomationRun"("incidentId");

-- CreateIndex
CREATE INDEX "AutomationRun_createdAt_idx" ON "AutomationRun"("createdAt");
