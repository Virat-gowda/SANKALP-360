-- CreateTable
CREATE TABLE "Sequence" (
    "name" TEXT NOT NULL PRIMARY KEY,
    "value" INTEGER NOT NULL DEFAULT 100
);

-- CreateTable
CREATE TABLE "Team" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "name" TEXT NOT NULL,
    "description" TEXT NOT NULL,
    "leadName" TEXT NOT NULL,
    "primaryOnCall" TEXT NOT NULL,
    "secondaryOnCall" TEXT NOT NULL,
    "escalationPolicy" TEXT NOT NULL,
    "membersCount" INTEGER NOT NULL DEFAULT 1,
    "membersJson" TEXT NOT NULL DEFAULT '[]',
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "updatedAt" DATETIME NOT NULL
);

-- CreateTable
CREATE TABLE "WorkspaceSetting" (
    "id" TEXT NOT NULL PRIMARY KEY DEFAULT 'default',
    "orgName" TEXT NOT NULL DEFAULT 'Enterprise Global Cloud SRE',
    "timezone" TEXT NOT NULL DEFAULT 'UTC (Coordinated Universal Time)',
    "notifySlack" BOOLEAN NOT NULL DEFAULT true,
    "notifyEmail" BOOLEAN NOT NULL DEFAULT true,
    "p1SlaHours" INTEGER NOT NULL DEFAULT 1,
    "p2SlaHours" INTEGER NOT NULL DEFAULT 4,
    "p3SlaHours" INTEGER NOT NULL DEFAULT 8,
    "p4SlaHours" INTEGER NOT NULL DEFAULT 24,
    "updatedAt" DATETIME NOT NULL
);

-- RedefineTables
PRAGMA defer_foreign_keys=ON;
PRAGMA foreign_keys=OFF;
CREATE TABLE "new_AuditEntry" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "incidentId" TEXT NOT NULL,
    "userId" TEXT,
    "actorName" TEXT NOT NULL DEFAULT 'SYSTEM',
    "action" TEXT NOT NULL,
    "field" TEXT,
    "oldValue" TEXT,
    "newValue" TEXT,
    "note" TEXT,
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT "AuditEntry_incidentId_fkey" FOREIGN KEY ("incidentId") REFERENCES "Incident" ("id") ON DELETE CASCADE ON UPDATE CASCADE,
    CONSTRAINT "AuditEntry_userId_fkey" FOREIGN KEY ("userId") REFERENCES "User" ("id") ON DELETE SET NULL ON UPDATE CASCADE
);
INSERT INTO "new_AuditEntry" ("action", "createdAt", "field", "id", "incidentId", "newValue", "note", "oldValue", "userId") SELECT "action", "createdAt", "field", "id", "incidentId", "newValue", "note", "oldValue", "userId" FROM "AuditEntry";
DROP TABLE "AuditEntry";
ALTER TABLE "new_AuditEntry" RENAME TO "AuditEntry";
CREATE INDEX "AuditEntry_incidentId_idx" ON "AuditEntry"("incidentId");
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
    "affectedService" TEXT NOT NULL,
    "affectedServices" TEXT NOT NULL DEFAULT '[]',
    "environment" TEXT NOT NULL DEFAULT 'Production',
    "customerImpact" BOOLEAN NOT NULL DEFAULT true,
    "slaTargetHours" INTEGER NOT NULL DEFAULT 4,
    "slaDeadline" DATETIME NOT NULL,
    "resolvedAt" DATETIME,
    "isOverdue" BOOLEAN NOT NULL DEFAULT false,
    "rootCauseSummary" TEXT,
    "externalTicket" TEXT,
    "tags" TEXT,
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "updatedAt" DATETIME NOT NULL,
    CONSTRAINT "Incident_assignedUserId_fkey" FOREIGN KEY ("assignedUserId") REFERENCES "User" ("id") ON DELETE SET NULL ON UPDATE CASCADE
);
INSERT INTO "new_Incident" ("affectedService", "assignedTeam", "assignedUserId", "category", "createdAt", "description", "environment", "externalTicket", "id", "isOverdue", "priority", "resolvedAt", "slaDeadline", "status", "tags", "title", "updatedAt") SELECT "affectedService", "assignedTeam", "assignedUserId", "category", "createdAt", "description", "environment", "externalTicket", "id", "isOverdue", "priority", "resolvedAt", "slaDeadline", "status", "tags", "title", "updatedAt" FROM "Incident";
DROP TABLE "Incident";
ALTER TABLE "new_Incident" RENAME TO "Incident";
CREATE INDEX "Incident_status_idx" ON "Incident"("status");
CREATE INDEX "Incident_priority_idx" ON "Incident"("priority");
CREATE INDEX "Incident_slaDeadline_idx" ON "Incident"("slaDeadline");
CREATE INDEX "Incident_assignedUserId_idx" ON "Incident"("assignedUserId");
CREATE INDEX "Incident_assignedTeam_idx" ON "Incident"("assignedTeam");
CREATE TABLE "new_Task" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "incidentId" TEXT NOT NULL,
    "userId" TEXT,
    "title" TEXT NOT NULL,
    "description" TEXT,
    "status" TEXT NOT NULL DEFAULT 'Pending',
    "priority" TEXT NOT NULL DEFAULT 'P2_High',
    "assigneeName" TEXT NOT NULL DEFAULT 'Unassigned',
    "completed" BOOLEAN NOT NULL DEFAULT false,
    "dueAt" DATETIME,
    "completedAt" DATETIME,
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "updatedAt" DATETIME NOT NULL,
    CONSTRAINT "Task_incidentId_fkey" FOREIGN KEY ("incidentId") REFERENCES "Incident" ("id") ON DELETE CASCADE ON UPDATE CASCADE,
    CONSTRAINT "Task_userId_fkey" FOREIGN KEY ("userId") REFERENCES "User" ("id") ON DELETE SET NULL ON UPDATE CASCADE
);
INSERT INTO "new_Task" ("completed", "completedAt", "createdAt", "description", "dueAt", "id", "incidentId", "title", "updatedAt", "userId") SELECT "completed", "completedAt", "createdAt", "description", "dueAt", "id", "incidentId", "title", "updatedAt", "userId" FROM "Task";
DROP TABLE "Task";
ALTER TABLE "new_Task" RENAME TO "Task";
CREATE INDEX "Task_incidentId_idx" ON "Task"("incidentId");
CREATE INDEX "Task_status_idx" ON "Task"("status");
PRAGMA foreign_keys=ON;
PRAGMA defer_foreign_keys=OFF;

-- CreateIndex
CREATE UNIQUE INDEX "Team_name_key" ON "Team"("name");
