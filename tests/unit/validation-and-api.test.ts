import { describe, it, expect } from "vitest";
import {
  CreateIncidentSchema,
  IncidentListQuerySchema,
  UpdateIncidentSchema,
} from "@/lib/validation/incidents";
import { apiError, apiSuccess, formatZodError } from "@/lib/api-response";

describe("Incident Zod Validation & Consistent API Response Shape", () => {
  it("validates query pagination defaults and rejects invalid tab values", () => {
    const parsed = IncidentListQuerySchema.parse({});
    expect(parsed.page).toBe(1);
    expect(parsed.limit).toBe(20);
    expect(parsed.tab).toBe("all");

    const bad = IncidentListQuerySchema.safeParse({ tab: "nonexistent" });
    expect(bad.success).toBe(false);
  });

  it("enforces CreateIncidentSchema constraints and returns structured Zod issues", () => {
    const bad = CreateIncidentSchema.safeParse({
      title: "Hi",
      description: "Too short",
    });
    expect(bad.success).toBe(false);
    if (!bad.success) {
      const formatted = formatZodError(bad.error);
      expect(formatted.some((i) => i.path === "title")).toBe(true);
      expect(formatted.some((i) => i.path === "description")).toBe(true);
    }

    const ok = CreateIncidentSchema.parse({
      title: "Payment webhook timeout surge",
      description: "Checkout payments timing out above 5 seconds in production cluster.",
    });
    expect(ok.status).toBe("Open");
    expect(ok.environment).toBe("Production");
  });

  it("rejects empty UpdateIncidentSchema payloads", () => {
    const empty = UpdateIncidentSchema.safeParse({});
    expect(empty.success).toBe(false);
  });

  it("returns uniform ok/error JSON envelopes", async () => {
    const successRes = apiSuccess({ count: 3 }, 201);
    expect(successRes.status).toBe(201);
    expect(await successRes.json()).toEqual({ ok: true, data: { count: 3 } });

    const errorRes = apiError("FORBIDDEN", "Access denied", 403);
    expect(errorRes.status).toBe(403);
    expect(await errorRes.json()).toEqual({
      ok: false,
      error: { code: "FORBIDDEN", message: "Access denied" },
    });
  });
});
