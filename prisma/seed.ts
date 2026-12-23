/**
 * SANKALP 360 — Prisma Database Seed
 * Run: npm run db:seed
 */
import { PrismaClient } from "@prisma/client";
import { resetAndSeedDatabase } from "../src/lib/seed-service";
import { ensureTrackingDataSeeded } from "../src/lib/tracker/seed-tracking";
import { ensurePlatformT2ToT7Seeded } from "../src/lib/seed-platform-t2-t7";
import { ensureSampleEvidenceSeeded } from "../src/lib/evidence/seed-evidence";

const prisma = new PrismaClient();

async function main() {
  console.log("Seeding SANKALP 360 database...");
  const result = await resetAndSeedDatabase(prisma);
  const tracking = await ensureTrackingDataSeeded(prisma);
  const platform = await ensurePlatformT2ToT7Seeded(prisma);
  const evidence = await ensureSampleEvidenceSeeded(prisma);
  console.log(
    `Seeded ${result.users.length} users, ${result.teamsCount} teams, ${result.incidentsCount} incidents, ${tracking.milestonesUpserted} milestones, ${platform.holidays} holidays, ${platform.helplines} helplines, ${evidence.seededEvidence} encrypted evidence.`
  );
}

main()
  .catch((error) => {
    console.error("Seed failed:", error);
    process.exit(1);
  })
  .finally(async () => {
    await prisma.$disconnect();
  });
