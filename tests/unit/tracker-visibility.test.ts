import { describe, it, expect } from "vitest";
import {
  computeTrackerDeadlineMetrics,
  generateTrackingLinkToken,
  hashTrackingToken,
  projectCaseTrackerDTO,
  verifySecretHash,
  type TrackerProjectionInput,
} from "@/lib/dal/tracker";

const baseRecord: TrackerProjectionInput = {
  id: "INC-360-101",
  trackingCode: "SK-2026-000101",
  title: "Payment Gateway Latency Spike",
  status: "Investigating",
  priority: "P1_Critical",
  category: "Application",
  domainSlug: "sre-operations",
  caseTypeKey: "incident",
  assignedTeam: "Core Engineering",
  leadResponder: "Rajesh Sharma",
  isAnonymous: false,
  isSensitive: false,
  isOverdue: false,
  escalationLevel: 1,
  acknowledgedAt: new Date("2026-12-22T09:10:00.000Z"),
  createdAt: new Date("2026-12-22T09:00:00.000Z"),
  slaDeadline: new Date("2026-12-22T19:00:00.000Z"),
  estimatedCompletionAt: new Date("2026-12-22T19:00:00.000Z"),
  milestoneDefs: [],
  statusEvents: [
    {
      id: "e1",
      milestoneKey: "submitted",
      milestoneLabel: "Submitted",
      actorName: "Reporter User",
      actorRole: "REPORTER",
      note: "Issue filed cleanly.",
      visibility: "PUBLIC",
      createdAt: new Date("2026-12-22T09:00:00.000Z"),
    },
    {
      id: "e2",
      milestoneKey: "under_review",
      milestoneLabel: "Internal Triage Note",
      actorName: "Vikram Mehta",
      actorRole: "ADMIN",
      note: "SECRET_INTERNAL_NOTE_DO_NOT_LEAK",
      visibility: "INTERNAL",
      createdAt: new Date("2026-12-22T09:05:00.000Z"),
    },
  ],
};

describe("Tracker Visibility Guard & Security (T1)", () => {
  it("strips INTERNAL events and staff telemetry from public viewer DTOs", () => {
    const dto = projectCaseTrackerDTO(
      baseRecord,
      "public",
      new Date("2026-12-22T10:00:00.000Z")
    );

    expect(dto.viewerMode).toBe("public");
    expect(dto.staffTelemetry).toBeUndefined();
    expect(dto.events).toHaveLength(1);
    expect(dto.events[0].visibility).toBe("PUBLIC");
    expect(JSON.stringify(dto)).not.toContain("SECRET_INTERNAL_NOTE_DO_NOT_LEAK");
    expect(JSON.stringify(dto)).not.toContain("Vikram Mehta");
  });

  it("exposes INTERNAL events and staff telemetry only to staff viewers", () => {
    const dto = projectCaseTrackerDTO(
      baseRecord,
      "staff",
      new Date("2026-12-22T10:00:00.000Z")
    );

    expect(dto.viewerMode).toBe("staff");
    expect(dto.staffTelemetry?.escalationLevel).toBe(1);
    expect(dto.events).toHaveLength(2);
    expect(JSON.stringify(dto)).toContain("SECRET_INTERNAL_NOTE_DO_NOT_LEAK");
  });

  it("masks title of sensitive cases for public viewers", () => {
    const dto = projectCaseTrackerDTO(
      { ...baseRecord, isSensitive: true },
      "public",
      new Date("2026-12-22T10:00:00.000Z")
    );
    expect(dto.title).toContain("Protected case update");
    expect(dto.title).not.toContain("Payment Gateway");
  });

  it("hashes tracking link tokens and verifies anonymous secrets in constant time", () => {
    const { rawToken, tokenHash } = generateTrackingLinkToken();
    expect(hashTrackingToken(rawToken)).toBe(tokenHash);
    expect(verifySecretHash(rawToken, tokenHash)).toBe(true);
    expect(verifySecretHash("wrong-secret", tokenHash)).toBe(false);
  });

  it("computes accurate ON_TRACK, AT_RISK, DUE_SOON, and OVERDUE metrics", () => {
    const start = new Date("2026-12-22T00:00:00.000Z");
    const end = new Date("2026-12-22T10:00:00.000Z"); // 600 min

    expect(
      computeTrackerDeadlineMetrics(
        start,
        end,
        "Investigating",
        false,
        new Date("2026-12-22T02:00:00.000Z")
      ).state
    ).toBe("ON_TRACK");

    expect(
      computeTrackerDeadlineMetrics(
        start,
        end,
        "Investigating",
        false,
        new Date("2026-12-22T08:30:00.000Z")
      ).state
    ).toBe("AT_RISK");

    expect(
      computeTrackerDeadlineMetrics(
        start,
        end,
        "Investigating",
        false,
        new Date("2026-12-22T09:30:00.000Z")
      ).state
    ).toBe("DUE_SOON");

    expect(
      computeTrackerDeadlineMetrics(
        start,
        end,
        "Investigating",
        false,
        new Date("2026-12-22T11:00:00.000Z")
      ).state
    ).toBe("OVERDUE");
  });
});
