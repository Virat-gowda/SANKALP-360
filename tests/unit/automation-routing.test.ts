import { describe, it, expect } from "vitest";
import { evaluateAutoTriage } from "@/lib/automation/triage";
import { resolveOnCallResponder } from "@/lib/automation/oncall";
import { selectAssignee } from "@/lib/automation/assignment";
import { evaluateEscalation } from "@/lib/automation/escalation";

describe("Auto-Triage", () => {
  it("classifies TLS/auth security incident as P1_Critical Security", () => {
    const result = evaluateAutoTriage({
      title: "Unauthorized SSO token spike and expired TLS certificate",
      description: "Production auth gateway returning 401 unauthorized across region.",
      source: "Prometheus",
    });

    expect(result.category).toBe("Security");
    expect(result.priority).toBe("P1_Critical");
    expect(result.matchedKeywords.length).toBeGreaterThan(0);
  });

  it("downgrades scheduled maintenance notices to P4_Low", () => {
    const result = evaluateAutoTriage({
      title: "Scheduled maintenance notice for non-critical dev environment",
      description: "Informational postgres vacuum notice.",
    });
    expect(result.priority).toBe("P4_Low");
  });
});

describe("On-Call Rotation & Assignment", () => {
  it("prefers active override over scheduled rotation", () => {
    const at = new Date("2026-01-05T12:00:00.000Z");
    const res = resolveOnCallResponder(
      {
        teamName: "SecOps",
        rotationType: "daily",
        rotationStart: new Date("2026-01-01T00:00:00.000Z"),
        participants: ["Alice", "Bob"],
        active: true,
      },
      [
        {
          userName: "Charlie",
          isOverride: true,
          startAt: new Date("2026-01-05T00:00:00.000Z"),
          endAt: new Date("2026-01-06T00:00:00.000Z"),
          reason: "PTO swap",
        },
      ],
      at
    );

    expect(res.source).toBe("override");
    expect(res.responderName).toBe("Charlie");
  });

  it("selects least-loaded team responder when no on-call responder is active", () => {
    const decision = selectAssignee({
      category: "Database",
      affectedServices: ["postgres-primary"],
      onCall: null,
      candidates: [
        { id: "u1", name: "Rohan", team: "Database SRE", openHighSeverityCount: 4 },
        { id: "u2", name: "Ananya", team: "Database SRE", openHighSeverityCount: 1 },
        { id: "u3", name: "Vikram", team: "SecOps", openHighSeverityCount: 0 },
      ],
    });

    expect(decision.assignedTeam).toBe("Database SRE");
    expect(decision.assignedUserId).toBe("u2");
    expect(decision.leadResponder).toBe("Ananya");
    expect(decision.strategy).toBe("least_loaded");
  });
});

describe("Escalation Engine", () => {
  const steps = [
    { level: 1, delayMinutes: 10, targetRole: "On-Call Lead", targetName: "Lead SRE", channel: "in-app" },
    { level: 2, delayMinutes: 25, targetRole: "Engineering Manager", targetName: "VP Ops", channel: "email" },
  ];

  it("escalates unacknowledged incidents past delayMinutes and stops once acknowledged", () => {
    const createdAt = new Date("2026-01-01T10:00:00.000Z");

    const escalateL1 = evaluateEscalation(
      {
        id: "INC-1",
        status: "Open",
        createdAt,
        acknowledgedAt: null,
        escalationLevel: 0,
      },
      steps,
      true,
      new Date("2026-01-01T10:15:00.000Z")
    );
    expect(escalateL1.shouldEscalate).toBe(true);
    expect(escalateL1.nextStep?.level).toBe(1);

    const haltedAfterAck = evaluateEscalation(
      {
        id: "INC-1",
        status: "Investigating",
        createdAt,
        acknowledgedAt: new Date("2026-01-01T10:16:00.000Z"),
        escalationLevel: 1,
      },
      steps,
      true,
      new Date("2026-01-01T10:40:00.000Z")
    );
    expect(haltedAfterAck.shouldEscalate).toBe(false);
  });
});
