-- CreateTable
CREATE TABLE "ApiKey" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "name" TEXT NOT NULL,
    "keyPrefix" TEXT NOT NULL,
    "keyHash" TEXT NOT NULL,
    "scopesJson" TEXT NOT NULL DEFAULT '["ingest:write"]',
    "hmacSecretEncrypted" TEXT,
    "rateLimitPerMinute" INTEGER NOT NULL DEFAULT 120,
    "createdById" TEXT,
    "lastUsedAt" DATETIME,
    "revokedAt" DATETIME,
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT "ApiKey_createdById_fkey" FOREIGN KEY ("createdById") REFERENCES "User" ("id") ON DELETE SET NULL ON UPDATE CASCADE
);

-- CreateTable
CREATE TABLE "IngestEvent" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "source" TEXT NOT NULL,
    "idempotencyKey" TEXT NOT NULL,
    "status" TEXT NOT NULL,
    "httpStatus" INTEGER NOT NULL DEFAULT 200,
    "signatureValid" BOOLEAN,
    "incidentId" TEXT,
    "apiKeyId" TEXT,
    "rawPayloadJson" TEXT NOT NULL,
    "normalizedJson" TEXT,
    "errorMessage" TEXT,
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT "IngestEvent_incidentId_fkey" FOREIGN KEY ("incidentId") REFERENCES "Incident" ("id") ON DELETE SET NULL ON UPDATE CASCADE,
    CONSTRAINT "IngestEvent_apiKeyId_fkey" FOREIGN KEY ("apiKeyId") REFERENCES "ApiKey" ("id") ON DELETE SET NULL ON UPDATE CASCADE
);

-- CreateIndex
CREATE UNIQUE INDEX "ApiKey_keyHash_key" ON "ApiKey"("keyHash");

-- CreateIndex
CREATE INDEX "ApiKey_revokedAt_idx" ON "ApiKey"("revokedAt");

-- CreateIndex
CREATE UNIQUE INDEX "IngestEvent_idempotencyKey_key" ON "IngestEvent"("idempotencyKey");

-- CreateIndex
CREATE INDEX "IngestEvent_source_idx" ON "IngestEvent"("source");

-- CreateIndex
CREATE INDEX "IngestEvent_status_idx" ON "IngestEvent"("status");

-- CreateIndex
CREATE INDEX "IngestEvent_createdAt_idx" ON "IngestEvent"("createdAt");

-- CreateIndex
CREATE INDEX "IngestEvent_incidentId_idx" ON "IngestEvent"("incidentId");
