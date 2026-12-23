import { describe, it, expect } from "vitest";
import {
  addBusinessMinutes,
  resumeSlaClock,
  deriveDeadlineVisualState,
} from "@/lib/sla/business-hours";
import {
  buildEscalationIdempotencyKey,
  evaluateEscalationLadderStep,
} from "@/lib/escalation/ladder";
import {
  redactPiiText,
  runRuleBasedExtensionAssessment,
} from "@/lib/ai/extension-advisor";
import {
  buildDeliveryEmail,
  renderDltSmsText,
  shouldSendNotification,
} from "@/lib/notifications/service";
import {
  coarsenCoordinates,
  findNearestServiceAreas,
  haversineDistanceKm,
  isLocationShareActive,
} from "@/lib/location/geo";
import {
  detectEmergencySignal,
  isSensitiveSafetyType,
} from "@/lib/emergency/detector";

describe("T2: Business-Hours SLA, Holidays & Pause Intervals", () => {
  it("skips weekends and configured India holidays when adding business minutes", () => {
    // Friday 2026-01-23 at 17:00 UTC + 120 mins (Sat/Sun skipped + Mon 2026-01-26 Republic Day skipped)
    const start = new Date("2026-01-23T17:00:00.000Z");
    const due = addBusinessMinutes(start, 120, {
      businessHoursOnly: true,
      workStartHour: 9,
      workEndHour: 18,
      workDays: [1, 2, 3, 4, 5],
      holidayDateKeys: ["2026-01-26"],
    });
    expect(due.toISOString()).toBe("2026-01-27T10:00:00.000Z");
  });

  it("extends resolveDueAt accurately when resuming from a pause interval", () => {
    const due = new Date("2026-12-23T12:00:00.000Z");
    const pausedAt = new Date("2026-12-22T10:00:00.000Z");
    const resumedAt = new Date("2026-12-22T11:30:00.000Z");
    const res = resumeSlaClock(due, pausedAt, resumedAt, 15);

    expect(res.pausedMinutesAdded).toBe(90);
    expect(res.totalPausedMinutes).toBe(105);
    expect(res.resolveDueAt.toISOString()).toBe("2026-12-23T13:30:00.000Z");
  });

  it("returns PAUSED visual state when pausedAt is present", () => {
    const res = deriveDeadlineVisualState({
      createdAt: new Date("2026-12-22T09:00:00.000Z"),
      dueAt: new Date("2026-12-23T09:00:00.000Z"),
      status: "Investigating",
      isOverdue: false,
      pausedAt: new Date("2026-12-22T12:00:00.000Z"),
    });
    expect(res.state).toBe("PAUSED");
  });
});

describe("T3: Escalation Ladder Idempotency", () => {
  it("escalates L0 -> L1 on breach and blocks duplicate escalation via unique key", () => {
    const due = new Date("2026-12-22T10:00:00.000Z");
    const now = new Date("2026-12-22T10:05:00.000Z");

    const first = evaluateEscalationLadderStep({
      incidentId: "INC-360-101",
      stageKey: "resolution",
      status: "Investigating",
      currentLevel: 0,
      dueAt: due,
      now,
    });
    expect(first.shouldEscalate).toBe(true);
    expect(first.toLevel).toBe(1);
    expect(first.idempotencyKey).toBe(buildEscalationIdempotencyKey("INC-360-101", "resolution", 1));

    const duplicate = evaluateEscalationLadderStep({
      incidentId: "INC-360-101",
      stageKey: "resolution",
      status: "Investigating",
      currentLevel: 0,
      dueAt: due,
      now,
      existingKeys: new Set([first.idempotencyKey]),
    });
    expect(duplicate.shouldEscalate).toBe(false);
  });
});

describe("T4: Extension Advisor, PII Redaction & Caps", () => {
  it("redacts emails, phones, and tracking codes before LLM calls", () => {
    const redacted = redactPiiText(
      "Contact me@example.com or +91 9876543210 regarding SK-2026-360101"
    );
    expect(redacted).not.toContain("me@example.com");
    expect(redacted).not.toContain("9876543210");
    expect(redacted).not.toContain("SK-2026-360101");
  });

  it("flags statutory cap breaches and marks output AI-generated advisory", () => {
    const res = runRuleBasedExtensionAssessment({
      incidentId: "INC-1",
      title: "Delay",
      reasonCategory: "STAFF_UNAVAILABLE",
      reasonText: "short",
      requestedExtraDays: 10,
      priorExtensionsOnCase: 2,
      totalExtendedDaysOnCase: 6,
      staffRecentExtensionCount: 5,
      evidenceCount: 0,
      maxExtensions: 2,
      maxTotalDays: 7,
      statutoryCapDays: 14,
    });
    expect(res.aiGenerated).toBe(true);
    expect(res.statutoryCapBreachWarning).toBe(true);
    expect(res.genuineness).toBe("LIKELY_NOT_GENUINE");
  });
});

describe("T5: Notifications, Quiet Hours & Sensitive Redaction", () => {
  it("renders DLT SMS variables and enforces emergency bypass over quiet hours", () => {
    const text = renderDltSmsText(
      "SANKALP: Complaint {#var#} received. Track: {#var#}",
      ["SK-2026-101", "https://example.com"]
    );
    expect(text).toBe("SANKALP: Complaint SK-2026-101 received. Track: https://example.com");

    // 19:00 UTC == 00:30 IST (inside 22:00-07:00 quiet hours)
    const night = new Date("2026-12-22T19:00:00.000Z");
    expect(
      shouldSendNotification({ eventKey: "UPDATE_ADDED", now: night }).allowed
    ).toBe(false);
    expect(
      shouldSendNotification({ eventKey: "EMERGENCY_ALERT", now: night, unsubscribedOptional: true }).allowed
    ).toBe(true);
  });

  it("redacts sensitive details from email subject & body", () => {
    const email = buildDeliveryEmail({
      trackingCode: "SK-2026-999",
      statusLabel: "Open",
      stepPercent: 20,
      expectedBy: "24 Dec",
      assignedTeam: "Safety Desk",
      trackUrl: "http://localhost:3000/track/SK-2026-999",
      eventTitle: "Confidential Minor Safety Incident",
      messageBody: "Detailed sensitive accusation text",
      isSensitive: true,
    });
    expect(email.subject).not.toContain("Minor Safety");
    expect(email.html).not.toContain("Detailed sensitive accusation text");
    expect(email.text).toContain("protected case update");
  });
});

describe("T6: Geo-Location Routing, Consent Expiry & Privacy Coarsening", () => {
  it("computes Haversine distance, nearest stations, active share TTL, and coarsens coords", () => {
    const origin = { lat: 12.9352, lng: 77.6245 };
    const distZero = haversineDistanceKm(origin, origin);
    expect(distZero).toBe(0);

    const nearest = findNearestServiceAreas(origin, [
      { id: "a", organizationName: "Far Station", domainSlug: "police-safety", centerLat: 13.05, centerLng: 77.7, radiusKm: 5, isDemoStation: true },
      { id: "b", organizationName: "Near Station", domainSlug: "police-safety", centerLat: 12.936, centerLng: 77.625, radiusKm: 5, isDemoStation: true },
    ]);
    expect(nearest[0].organizationName).toBe("Near Station");
    expect(nearest[0].insideRadius).toBe(true);

    const coarsened = coarsenCoordinates({ lat: 12.935289, lng: 77.624512 });
    expect(coarsened).toEqual({ lat: 12.94, lng: 77.62 });

    expect(
      isLocationShareActive(
        { consentGivenAt: new Date("2026-12-22T00:00:00Z"), expiresAt: new Date("2026-12-22T01:00:00Z") },
        new Date("2026-12-22T00:30:00Z")
      )
    ).toBe(true);
    expect(
      isLocationShareActive(
        { consentGivenAt: new Date("2026-12-22T00:00:00Z"), expiresAt: new Date("2026-12-22T01:00:00Z"), stoppedAt: new Date("2026-12-22T00:15:00Z") },
        new Date("2026-12-22T00:30:00Z")
      )
    ).toBe(false);
  });
});

describe("T7: Emergency Keyword Detection (EN / HI / KN)", () => {
  it("detects immediate danger signals in English, Hindi, and Kannada", () => {
    expect(detectEmergencySignal("There is fire and smoke in the building").isEmergency).toBe(true);
    expect(detectEmergencySignal("यहाँ आग लगी है मदद करो").language).toBe("hi");
    expect(detectEmergencySignal("ಇಲ್ಲಿ ಅಪಘಾತ ಆಗಿದೆ ತುರ್ತು ಸಹಾಯ").language).toBe("kn");
    expect(detectEmergencySignal("My cafe invoice was delayed by 10 minutes").isEmergency).toBe(false);
    expect(isSensitiveSafetyType("WOMEN_SAFETY")).toBe(true);
    expect(isSensitiveSafetyType("CHILD_SAFETY")).toBe(true);
  });
});
