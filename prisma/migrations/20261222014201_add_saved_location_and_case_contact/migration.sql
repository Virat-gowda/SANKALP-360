-- AlterTable
ALTER TABLE "Incident" ADD COLUMN "locationAddress" TEXT;
ALTER TABLE "Incident" ADD COLUMN "locationLat" REAL;
ALTER TABLE "Incident" ADD COLUMN "locationLng" REAL;
ALTER TABLE "Incident" ADD COLUMN "reporterEmail" TEXT;
ALTER TABLE "Incident" ADD COLUMN "reporterPhone" TEXT;

-- CreateTable
CREATE TABLE "SavedLocation" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "userId" TEXT,
    "label" TEXT NOT NULL,
    "address" TEXT NOT NULL,
    "lat" REAL NOT NULL,
    "lng" REAL NOT NULL,
    "landmark" TEXT,
    "incidentId" TEXT,
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT "SavedLocation_incidentId_fkey" FOREIGN KEY ("incidentId") REFERENCES "Incident" ("id") ON DELETE SET NULL ON UPDATE CASCADE
);

-- CreateIndex
CREATE INDEX "SavedLocation_userId_idx" ON "SavedLocation"("userId");
