-- CreateTable
CREATE TABLE "Evidence" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "incidentId" TEXT NOT NULL,
    "uploadedById" TEXT,
    "uploadedByName" TEXT NOT NULL DEFAULT 'Citizen',
    "originalName" TEXT NOT NULL,
    "mimeType" TEXT NOT NULL,
    "sizeBytes" INTEGER NOT NULL,
    "sha256" TEXT NOT NULL,
    "storageKey" TEXT NOT NULL,
    "encryptionAlgo" TEXT NOT NULL DEFAULT 'AES-256-GCM',
    "evidenceKind" TEXT NOT NULL DEFAULT 'OTHER',
    "metadataJson" TEXT NOT NULL DEFAULT '{}',
    "immutable" BOOLEAN NOT NULL DEFAULT true,
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT "Evidence_incidentId_fkey" FOREIGN KEY ("incidentId") REFERENCES "Incident" ("id") ON DELETE CASCADE ON UPDATE CASCADE
);

-- CreateTable
CREATE TABLE "EvidenceCustodyLog" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "evidenceId" TEXT NOT NULL,
    "actorId" TEXT,
    "actorName" TEXT NOT NULL DEFAULT 'SYSTEM',
    "action" TEXT NOT NULL,
    "details" TEXT,
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT "EvidenceCustodyLog_evidenceId_fkey" FOREIGN KEY ("evidenceId") REFERENCES "Evidence" ("id") ON DELETE CASCADE ON UPDATE CASCADE
);

-- CreateTable
CREATE TABLE "EvidenceAnalysis" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "evidenceId" TEXT NOT NULL,
    "provider" TEXT NOT NULL DEFAULT 'fallback',
    "riskLevel" TEXT NOT NULL DEFAULT 'LOW',
    "confidence" INTEGER NOT NULL DEFAULT 75,
    "findingsJson" TEXT NOT NULL DEFAULT '[]',
    "unverifiedJson" TEXT NOT NULL DEFAULT '[]',
    "strengthTipsJson" TEXT NOT NULL DEFAULT '[]',
    "reviewStatus" TEXT NOT NULL DEFAULT 'PENDING',
    "reviewedByName" TEXT,
    "reviewNote" TEXT,
    "reviewedAt" DATETIME,
    "aiGenerated" BOOLEAN NOT NULL DEFAULT true,
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT "EvidenceAnalysis_evidenceId_fkey" FOREIGN KEY ("evidenceId") REFERENCES "Evidence" ("id") ON DELETE CASCADE ON UPDATE CASCADE
);

-- CreateIndex
CREATE INDEX "Evidence_incidentId_createdAt_idx" ON "Evidence"("incidentId", "createdAt");

-- CreateIndex
CREATE INDEX "Evidence_sha256_idx" ON "Evidence"("sha256");

-- CreateIndex
CREATE INDEX "EvidenceCustodyLog_evidenceId_createdAt_idx" ON "EvidenceCustodyLog"("evidenceId", "createdAt");

-- CreateIndex
CREATE UNIQUE INDEX "EvidenceAnalysis_evidenceId_key" ON "EvidenceAnalysis"("evidenceId");
