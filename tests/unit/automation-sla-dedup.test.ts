import { describe, it, expect } from "vitest";
import {
  computeSlaDeadlines,
  DEFAULT_SLA_POLICIES,
  evaluateSlaStatus,
} from "@/lib/automation/sla";
import {
  computeIncidentFingerprint,
  findMatchingParentIncident,
} from "@/lib/automation/dedup";

describe("SLA Engine", () => {
  it("computes P1 critical ack (15m) and resolve (4h) deadlines accurately", () => {
    const createdAt = new Date("2026-01-01T10:00:00.000Z");
    const deadlines = computeSlaDeadlines(createdAt, DEFAULT_SLA_POLICIES.P1_Critical);

    expect(deadlines.slaAckDeadline.toISOString()).toBe("2026-01-01T10:15:00.000Z");
    expect(deadlines.slaDeadline.toISOString()).toBe("2026-01-01T14:00:00.000Z");
    expect(deadlines.slaTargetHours).toBe(4);
  });

  it("triggers 50% warning, 80% warning, and breach flags idempotently", () => {
    const createdAt = new Date("2026-01-01T10:00:00.000Z");
    const slaAckDeadline = new Date("2026-01-01T10:15:00.000Z");
    const slaDeadline = new Date("2026-01-01T14:00:00.000Z"); // 240 min window

    const baseIncident = {
      id: "INC-360-900",
      status: "Open",
      createdAt,
      slaDeadline,
      slaAckDeadline,
      acknowledgedAt: null,
      isOverdue: false,
      slaWarning50Sent: false,
      slaWarning80Sent: false,
      slaBreachNotified: false,
    };

    const at55Pct = evaluateSlaStatus(
      baseIncident,
      DEFAULT_SLA_POLICIES.P1_Critical,
      new Date("2026-01-01T12:12:00.000Z") // 132m / 240m = 55%
    );
    expect(at55Pct.shouldWarn50).toBe(true);
    expect(at55Pct.shouldWarn80).toBe(false);
    expect(at55Pct.shouldFlagOverdue).toBe(false);
    expect(at55Pct.ackBreached).toBe(true);

    const at85Pct = evaluateSlaStatus(
      { ...baseIncident, slaWarning50Sent: true },
      DEFAULT_SLA_POLICIES.P1_Critical,
      new Date("2026-01-01T13:24:00.000Z") // 204m / 240m = 85%
    );
    expect(at85Pct.shouldWarn50).toBe(false);
    expect(at85Pct.shouldWarn80).toBe(true);

    const breached = evaluateSlaStatus(
      { ...baseIncident, slaWarning50Sent: true, slaWarning80Sent: true },
      DEFAULT_SLA_POLICIES.P1_Critical,
      new Date("2026-01-01T14:05:00.000Z")
    );
    expect(breached.shouldFlagOverdue).toBe(true);
    expect(breached.shouldNotifyBreach).toBe(true);

    // Already notified & flagged -> idempotent no-op
    const repeated = evaluateSlaStatus(
      {
        ...baseIncident,
        isOverdue: true,
        slaWarning50Sent: true,
        slaWarning80Sent: true,
        slaBreachNotified: true,
      },
      DEFAULT_SLA_POLICIES.P1_Critical,
      new Date("2026-01-01T14:15:00.000Z")
    );
    expect(repeated.shouldFlagOverdue).toBe(false);
    expect(repeated.shouldNotifyBreach).toBe(false);
  });

  it("never triggers warnings or overdue flags on Resolved/Closed incidents", () => {
    const res = evaluateSlaStatus(
      {
        id: "INC-360-901",
        status: "Resolved",
        createdAt: new Date("2026-01-01T10:00:00.000Z"),
        slaDeadline: new Date("2026-01-01T11:00:00.000Z"),
        slaAckDeadline: new Date("2026-01-01T10:15:00.000Z"),
        acknowledgedAt: null,
        isOverdue: false,
        slaWarning50Sent: false,
        slaWarning80Sent: false,
        slaBreachNotified: false,
      },
      DEFAULT_SLA_POLICIES.P1_Critical,
      new Date("2026-01-01T15:00:00.000Z")
    );
    expect(res.shouldFlagOverdue).toBe(false);
    expect(res.shouldWarn50).toBe(false);
    expect(res.shouldWarn80).toBe(false);
    expect(res.shouldNotifyBreach).toBe(false);
  });
});

describe("Deduplication & Correlation", () => {
  it("normalizes service, alert name, and environment into a stable fingerprint", () => {
    const fp1 = computeIncidentFingerprint({
      service: "Checkout API",
      alertName: "High_504_Rate",
      environment: "Production",
    });
    const fp2 = computeIncidentFingerprint({
      service: " checkout-api ",
      alertName: "high 504 rate",
      environment: "production",
    });
    expect(fp1).toBe(fp2);
    expect(fp1).toHaveLength(24);
  });

  it("matches only active incidents inside the deduplication time window", () => {
    const now = new Date("2026-01-01T12:00:00.000Z");
    const fp = computeIncidentFingerprint({
      service: "payments-db",
      alertName: "ConnectionPoolExhausted",
    });

    const match = findMatchingParentIncident(
      fp,
      [
        {
          id: "INC-OLD",
          fingerprint: fp,
          status: "Open",
          createdAt: new Date("2026-01-01T10:00:00.000Z"), // outside 60m window
          occurrenceCount: 1,
        },
        {
          id: "INC-CLOSED",
          fingerprint: fp,
          status: "Resolved",
          createdAt: new Date("2026-01-01T11:50:00.000Z"), // resolved -> skip
          occurrenceCount: 2,
        },
        {
          id: "INC-ACTIVE",
          fingerprint: fp,
          status: "Investigating",
          createdAt: new Date("2026-01-01T11:30:00.000Z"), // active & inside window
          occurrenceCount: 3,
        },
      ],
      60,
      now
    );

    expect(match?.id).toBe("INC-ACTIVE");
  });
});
