import { describe, it, expect, beforeAll } from "vitest";
import {
  computeHmacSignature,
  decryptSecret,
  deriveIdempotencyKey,
  encryptSecret,
  generateApiKey,
  hashApiKey,
  verifyHmacSignature,
} from "@/lib/ingest/security";
import { mapPrometheusPayload } from "@/lib/ingest/mappers";

beforeAll(() => {
  process.env.DATABASE_URL ??= "file:./dev.db";
  process.env.AUTH_SECRET ??= "test-auth-secret-at-least-16-chars-long";
});

describe("Webhook & API Key Security", () => {
  it("generates prefixed keys whose hash matches hashApiKey()", () => {
    const generated = generateApiKey();
    expect(generated.rawKey.startsWith("sk_s360_")).toBe(true);
    expect(generated.keyHash).toBe(hashApiKey(generated.rawKey));
    expect(generated.keyHash).toHaveLength(64);
  });

  it("encrypts and decrypts HMAC secrets with AES-256-GCM", () => {
    const secret = "whsec_demo_secret_123456";
    const encrypted = encryptSecret(secret);
    expect(encrypted).not.toContain(secret);
    expect(decryptSecret(encrypted)).toBe(secret);
  });

  it("verifies valid HMAC signatures and rejects tampered payloads", () => {
    const secret = "whsec_verification_key";
    const payload = JSON.stringify({ event: "alert", value: 42 });
    const sig = computeHmacSignature(secret, payload);

    expect(verifyHmacSignature(secret, payload, sig)).toBe(true);
    expect(verifyHmacSignature(secret, `${payload} `, sig)).toBe(false);
    expect(verifyHmacSignature(secret, payload, "sha256=deadbeef")).toBe(false);
  });

  it("derives deterministic idempotency keys from header or body hash", () => {
    const k1 = deriveIdempotencyKey("prometheus", '{"a":1}', "evt-999");
    expect(k1).toBe("prometheus:evt-999");

    const k2 = deriveIdempotencyKey("generic", '{"a":1}', null);
    const k3 = deriveIdempotencyKey("generic", '{"a":1}', null);
    expect(k2).toBe(k3);
    expect(k2.startsWith("generic:sha256:")).toBe(true);
  });
});

describe("Ingest Payload Mappers", () => {
  it("normalizes Prometheus Alertmanager alert payloads", () => {
    const alerts = mapPrometheusPayload({
      status: "firing",
      alerts: [
        {
          status: "firing",
          labels: {
            alertname: "HighErrorRate",
            service: "checkout-api",
            env: "production",
            severity: "critical",
          },
          annotations: {
            summary: "Checkout API 5xx surge",
            description: "Error rate exceeded 5% over 5 minutes.",
          },
        },
      ],
    });

    expect(alerts).toHaveLength(1);
    expect(alerts[0].alertName).toBe("HighErrorRate");
    expect(alerts[0].service).toBe("checkout-api");
    expect(alerts[0].severityHint).toBe("P1_Critical");
  });
});
