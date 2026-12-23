-- CreateTable
CREATE TABLE "DemoClockSetting" (
    "id" TEXT NOT NULL PRIMARY KEY DEFAULT 'default',
    "simulatedNowIso" TEXT,
    "offsetMinutes" INTEGER NOT NULL DEFAULT 0,
    "updatedAt" DATETIME NOT NULL
);

-- CreateTable
CREATE TABLE "HolidayCalendar" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "countryCode" TEXT NOT NULL DEFAULT 'IN',
    "region" TEXT NOT NULL DEFAULT 'NATIONAL',
    "dateKey" TEXT NOT NULL,
    "name" TEXT NOT NULL,
    "isNational" BOOLEAN NOT NULL DEFAULT true,
    "active" BOOLEAN NOT NULL DEFAULT true,
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- CreateTable
CREATE TABLE "SlaClock" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "incidentId" TEXT NOT NULL,
    "stageKey" TEXT NOT NULL DEFAULT 'resolution',
    "ackDueAt" DATETIME NOT NULL,
    "firstResponseDueAt" DATETIME NOT NULL,
    "resolveDueAt" DATETIME NOT NULL,
    "pausedAt" DATETIME,
    "totalPausedMinutes" INTEGER NOT NULL DEFAULT 0,
    "pauseHistoryJson" TEXT NOT NULL DEFAULT '[]',
    "businessHoursOnly" BOOLEAN NOT NULL DEFAULT true,
    "workStartHour" INTEGER NOT NULL DEFAULT 9,
    "workEndHour" INTEGER NOT NULL DEFAULT 18,
    "workDaysJson" TEXT NOT NULL DEFAULT '[1,2,3,4,5]',
    "updatedAt" DATETIME NOT NULL,
    CONSTRAINT "SlaClock_incidentId_fkey" FOREIGN KEY ("incidentId") REFERENCES "Incident" ("id") ON DELETE CASCADE ON UPDATE CASCADE
);

-- CreateTable
CREATE TABLE "EscalationEvent" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "incidentId" TEXT NOT NULL,
    "fromLevel" INTEGER NOT NULL,
    "toLevel" INTEGER NOT NULL,
    "status" TEXT NOT NULL DEFAULT 'OPEN',
    "targetResponder" TEXT NOT NULL,
    "targetRole" TEXT NOT NULL,
    "responseDueAt" DATETIME NOT NULL,
    "respondedById" TEXT,
    "respondedByName" TEXT,
    "resolutionAction" TEXT,
    "reason" TEXT,
    "idempotencyKey" TEXT NOT NULL,
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "respondedAt" DATETIME,
    CONSTRAINT "EscalationEvent_incidentId_fkey" FOREIGN KEY ("incidentId") REFERENCES "Incident" ("id") ON DELETE CASCADE ON UPDATE CASCADE
);

-- CreateTable
CREATE TABLE "DomainQuotaPolicy" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "domainSlug" TEXT NOT NULL,
    "maxExtensions" INTEGER NOT NULL DEFAULT 2,
    "maxTotalDays" INTEGER NOT NULL DEFAULT 7,
    "statutoryCapDays" INTEGER NOT NULL DEFAULT 30,
    "updatedAt" DATETIME NOT NULL
);

-- CreateTable
CREATE TABLE "ExtensionRequest" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "incidentId" TEXT NOT NULL,
    "requestedById" TEXT,
    "requestedByName" TEXT NOT NULL,
    "reasonCategory" TEXT NOT NULL,
    "reasonText" TEXT NOT NULL,
    "requestedNewDeadline" DATETIME NOT NULL,
    "attachmentsJson" TEXT NOT NULL DEFAULT '[]',
    "status" TEXT NOT NULL DEFAULT 'PENDING',
    "decidedById" TEXT,
    "decidedByName" TEXT,
    "decisionNote" TEXT,
    "approvedDeadline" DATETIME,
    "statutoryCapBreachWarning" BOOLEAN NOT NULL DEFAULT false,
    "userSatisfactionRating" TEXT,
    "userFeedbackNote" TEXT,
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "decidedAt" DATETIME,
    CONSTRAINT "ExtensionRequest_incidentId_fkey" FOREIGN KEY ("incidentId") REFERENCES "Incident" ("id") ON DELETE CASCADE ON UPDATE CASCADE
);

-- CreateTable
CREATE TABLE "ExtensionAssessment" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "extensionRequestId" TEXT NOT NULL,
    "provider" TEXT NOT NULL DEFAULT 'fallback',
    "genuineness" TEXT NOT NULL,
    "confidence" INTEGER NOT NULL,
    "reasonsJson" TEXT NOT NULL DEFAULT '[]',
    "suggestedDays" INTEGER NOT NULL DEFAULT 1,
    "risksJson" TEXT NOT NULL DEFAULT '[]',
    "aiGenerated" BOOLEAN NOT NULL DEFAULT true,
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT "ExtensionAssessment_extensionRequestId_fkey" FOREIGN KEY ("extensionRequestId") REFERENCES "ExtensionRequest" ("id") ON DELETE CASCADE ON UPDATE CASCADE
);

-- CreateTable
CREATE TABLE "SmsTemplateRegistry" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "eventKey" TEXT NOT NULL,
    "templateId" TEXT NOT NULL,
    "senderId" TEXT NOT NULL DEFAULT 'SNKLP3',
    "text" TEXT NOT NULL,
    "variablesJson" TEXT NOT NULL DEFAULT '[]',
    "approvalStatus" TEXT NOT NULL DEFAULT 'PENDING',
    "notes" TEXT,
    "updatedAt" DATETIME NOT NULL
);

-- CreateTable
CREATE TABLE "NotificationPreference" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "userId" TEXT NOT NULL,
    "channelsByEventJson" TEXT NOT NULL DEFAULT '{}',
    "quietHoursStart" TEXT NOT NULL DEFAULT '22:00',
    "quietHoursEnd" TEXT NOT NULL DEFAULT '07:00',
    "timezone" TEXT NOT NULL DEFAULT 'Asia/Kolkata',
    "locale" TEXT NOT NULL DEFAULT 'en',
    "unsubscribedOptional" BOOLEAN NOT NULL DEFAULT false,
    "whatsappEnabled" BOOLEAN NOT NULL DEFAULT false,
    "updatedAt" DATETIME NOT NULL
);

-- CreateTable
CREATE TABLE "NotificationMessage" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "incidentId" TEXT,
    "userId" TEXT,
    "eventKey" TEXT NOT NULL,
    "channel" TEXT NOT NULL,
    "recipient" TEXT NOT NULL,
    "subject" TEXT NOT NULL,
    "body" TEXT NOT NULL,
    "htmlBody" TEXT,
    "status" TEXT NOT NULL DEFAULT 'QUEUED',
    "providerId" TEXT,
    "attempts" INTEGER NOT NULL DEFAULT 1,
    "isCritical" BOOLEAN NOT NULL DEFAULT false,
    "isSensitiveRedacted" BOOLEAN NOT NULL DEFAULT false,
    "errorMessage" TEXT,
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "deliveredAt" DATETIME
);

-- CreateTable
CREATE TABLE "ServiceArea" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "organizationName" TEXT NOT NULL,
    "domainSlug" TEXT NOT NULL,
    "centerLat" REAL NOT NULL,
    "centerLng" REAL NOT NULL,
    "radiusKm" REAL NOT NULL DEFAULT 10,
    "contactEmail" TEXT,
    "isDemoStation" BOOLEAN NOT NULL DEFAULT true,
    "active" BOOLEAN NOT NULL DEFAULT true,
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- CreateTable
CREATE TABLE "LocationShare" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "incidentId" TEXT NOT NULL,
    "sharedById" TEXT,
    "tokenHash" TEXT NOT NULL,
    "consentGivenAt" DATETIME NOT NULL,
    "expiresAt" DATETIME NOT NULL,
    "stoppedAt" DATETIME,
    "retentionHours" INTEGER NOT NULL DEFAULT 24,
    "coarsenedAt" DATETIME,
    "lastLat" REAL,
    "lastLng" REAL,
    "lastAccuracyM" REAL,
    "lastAddress" TEXT,
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "updatedAt" DATETIME NOT NULL,
    CONSTRAINT "LocationShare_incidentId_fkey" FOREIGN KEY ("incidentId") REFERENCES "Incident" ("id") ON DELETE CASCADE ON UPDATE CASCADE
);

-- CreateTable
CREATE TABLE "LocationPoint" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "locationShareId" TEXT NOT NULL,
    "lat" REAL NOT NULL,
    "lng" REAL NOT NULL,
    "accuracyM" REAL,
    "recordedAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT "LocationPoint_locationShareId_fkey" FOREIGN KEY ("locationShareId") REFERENCES "LocationShare" ("id") ON DELETE CASCADE ON UPDATE CASCADE
);

-- CreateTable
CREATE TABLE "EmergencyContactNumber" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "number" TEXT NOT NULL,
    "label" TEXT NOT NULL,
    "category" TEXT NOT NULL,
    "description" TEXT NOT NULL,
    "verifiedSourceUrl" TEXT NOT NULL,
    "lastVerifiedAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "active" BOOLEAN NOT NULL DEFAULT true,
    "sortOrder" INTEGER NOT NULL DEFAULT 0
);

-- CreateTable
CREATE TABLE "EmergencyAlert" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "incidentId" TEXT NOT NULL,
    "emergencyType" TEXT NOT NULL,
    "peopleAffected" INTEGER NOT NULL DEFAULT 1,
    "contactPhone" TEXT,
    "isAnonymous" BOOLEAN NOT NULL DEFAULT false,
    "isDemoDrill" BOOLEAN NOT NULL DEFAULT true,
    "locationLat" REAL,
    "locationLng" REAL,
    "locationAddress" TEXT,
    "locationAccuracyM" REAL,
    "smsFallbackUsed" BOOLEAN NOT NULL DEFAULT false,
    "dispatchedStationsJson" TEXT NOT NULL DEFAULT '[]',
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT "EmergencyAlert_incidentId_fkey" FOREIGN KEY ("incidentId") REFERENCES "Incident" ("id") ON DELETE CASCADE ON UPDATE CASCADE
);

-- CreateTable
CREATE TABLE "ResponderAcknowledgement" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "emergencyAlertId" TEXT NOT NULL,
    "responderId" TEXT,
    "responderName" TEXT NOT NULL,
    "stationName" TEXT NOT NULL,
    "status" TEXT NOT NULL DEFAULT 'ACKNOWLEDGED',
    "note" TEXT,
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT "ResponderAcknowledgement_emergencyAlertId_fkey" FOREIGN KEY ("emergencyAlertId") REFERENCES "EmergencyAlert" ("id") ON DELETE CASCADE ON UPDATE CASCADE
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
    "nextDeadlineAt" DATETIME,
    "isEmergency" BOOLEAN NOT NULL DEFAULT false,
    "extensionCount" INTEGER NOT NULL DEFAULT 0,
    "totalExtendedDays" INTEGER NOT NULL DEFAULT 0,
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "updatedAt" DATETIME NOT NULL,
    CONSTRAINT "Incident_assignedUserId_fkey" FOREIGN KEY ("assignedUserId") REFERENCES "User" ("id") ON DELETE SET NULL ON UPDATE CASCADE,
    CONSTRAINT "Incident_acknowledgedById_fkey" FOREIGN KEY ("acknowledgedById") REFERENCES "User" ("id") ON DELETE SET NULL ON UPDATE CASCADE,
    CONSTRAINT "Incident_parentIncidentId_fkey" FOREIGN KEY ("parentIncidentId") REFERENCES "Incident" ("id") ON DELETE SET NULL ON UPDATE CASCADE
);
INSERT INTO "new_Incident" ("acknowledgedAt", "acknowledgedById", "affectedService", "affectedServices", "anonymousSecretHash", "assignedTeam", "assignedUserId", "caseTypeKey", "category", "createdAt", "customerImpact", "description", "domainSlug", "environment", "escalationLevel", "estimatedCompletionAt", "externalTicket", "fingerprint", "id", "isAnonymous", "isOverdue", "isSensitive", "lastEscalatedAt", "leadResponder", "occurrenceCount", "parentIncidentId", "priority", "reportedBy", "resolvedAt", "rootCause", "rootCauseSummary", "slaAckDeadline", "slaBreachNotified", "slaDeadline", "slaStatus", "slaTargetHours", "slaWarning50Sent", "slaWarning80Sent", "source", "status", "suggestedStatus", "tags", "title", "trackingCode", "updatedAt") SELECT "acknowledgedAt", "acknowledgedById", "affectedService", "affectedServices", "anonymousSecretHash", "assignedTeam", "assignedUserId", "caseTypeKey", "category", "createdAt", "customerImpact", "description", "domainSlug", "environment", "escalationLevel", "estimatedCompletionAt", "externalTicket", "fingerprint", "id", "isAnonymous", "isOverdue", "isSensitive", "lastEscalatedAt", "leadResponder", "occurrenceCount", "parentIncidentId", "priority", "reportedBy", "resolvedAt", "rootCause", "rootCauseSummary", "slaAckDeadline", "slaBreachNotified", "slaDeadline", "slaStatus", "slaTargetHours", "slaWarning50Sent", "slaWarning80Sent", "source", "status", "suggestedStatus", "tags", "title", "trackingCode", "updatedAt" FROM "Incident";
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
PRAGMA foreign_keys=ON;
PRAGMA defer_foreign_keys=OFF;

-- CreateIndex
CREATE INDEX "HolidayCalendar_dateKey_active_idx" ON "HolidayCalendar"("dateKey", "active");

-- CreateIndex
CREATE UNIQUE INDEX "HolidayCalendar_countryCode_region_dateKey_key" ON "HolidayCalendar"("countryCode", "region", "dateKey");

-- CreateIndex
CREATE UNIQUE INDEX "SlaClock_incidentId_key" ON "SlaClock"("incidentId");

-- CreateIndex
CREATE INDEX "SlaClock_resolveDueAt_idx" ON "SlaClock"("resolveDueAt");

-- CreateIndex
CREATE UNIQUE INDEX "EscalationEvent_idempotencyKey_key" ON "EscalationEvent"("idempotencyKey");

-- CreateIndex
CREATE INDEX "EscalationEvent_incidentId_createdAt_idx" ON "EscalationEvent"("incidentId", "createdAt");

-- CreateIndex
CREATE INDEX "EscalationEvent_status_responseDueAt_idx" ON "EscalationEvent"("status", "responseDueAt");

-- CreateIndex
CREATE UNIQUE INDEX "DomainQuotaPolicy_domainSlug_key" ON "DomainQuotaPolicy"("domainSlug");

-- CreateIndex
CREATE INDEX "ExtensionRequest_incidentId_createdAt_idx" ON "ExtensionRequest"("incidentId", "createdAt");

-- CreateIndex
CREATE INDEX "ExtensionRequest_status_createdAt_idx" ON "ExtensionRequest"("status", "createdAt");

-- CreateIndex
CREATE UNIQUE INDEX "ExtensionAssessment_extensionRequestId_key" ON "ExtensionAssessment"("extensionRequestId");

-- CreateIndex
CREATE UNIQUE INDEX "SmsTemplateRegistry_eventKey_key" ON "SmsTemplateRegistry"("eventKey");

-- CreateIndex
CREATE UNIQUE INDEX "NotificationPreference_userId_key" ON "NotificationPreference"("userId");

-- CreateIndex
CREATE INDEX "NotificationMessage_incidentId_createdAt_idx" ON "NotificationMessage"("incidentId", "createdAt");

-- CreateIndex
CREATE INDEX "NotificationMessage_channel_status_idx" ON "NotificationMessage"("channel", "status");

-- CreateIndex
CREATE INDEX "NotificationMessage_createdAt_idx" ON "NotificationMessage"("createdAt");

-- CreateIndex
CREATE UNIQUE INDEX "ServiceArea_organizationName_key" ON "ServiceArea"("organizationName");

-- CreateIndex
CREATE INDEX "ServiceArea_domainSlug_active_idx" ON "ServiceArea"("domainSlug", "active");

-- CreateIndex
CREATE UNIQUE INDEX "LocationShare_tokenHash_key" ON "LocationShare"("tokenHash");

-- CreateIndex
CREATE INDEX "LocationShare_incidentId_idx" ON "LocationShare"("incidentId");

-- CreateIndex
CREATE INDEX "LocationShare_expiresAt_idx" ON "LocationShare"("expiresAt");

-- CreateIndex
CREATE INDEX "LocationPoint_locationShareId_recordedAt_idx" ON "LocationPoint"("locationShareId", "recordedAt");

-- CreateIndex
CREATE UNIQUE INDEX "EmergencyContactNumber_number_key" ON "EmergencyContactNumber"("number");

-- CreateIndex
CREATE UNIQUE INDEX "EmergencyAlert_incidentId_key" ON "EmergencyAlert"("incidentId");

-- CreateIndex
CREATE INDEX "EmergencyAlert_isDemoDrill_createdAt_idx" ON "EmergencyAlert"("isDemoDrill", "createdAt");

-- CreateIndex
CREATE INDEX "ResponderAcknowledgement_emergencyAlertId_createdAt_idx" ON "ResponderAcknowledgement"("emergencyAlertId", "createdAt");
