import { describe, it, expect, beforeAll } from "vitest";
import { generateSync } from "otplib";
import {
  checkAuthRateLimit,
  clearAuthRateLimit,
  computeNextLockoutState,
  createTotpEnrollment,
  evaluatePasswordStrength,
  generateNumericOtp,
  generateVerificationToken,
  MAX_FAILED_LOGIN_ATTEMPTS,
  timingSafeTokenMatch,
  verifyTotpCode,
} from "@/lib/auth-security";

beforeAll(() => {
  process.env.DATABASE_URL ??= "file:./dev.db";
  process.env.AUTH_SECRET ??= "test-auth-secret-at-least-16-chars-long";
});

describe("Auth Lifecycle & Account Security", () => {
  it("enforces strong password policy requirements", () => {
    const weak = evaluatePasswordStrength("weakpass");
    expect(weak.label).toBe("Weak");
    expect(weak.issues.length).toBeGreaterThan(0);

    const strong = evaluatePasswordStrength("Sankalp@2026!");
    expect(strong.label).toBe("Strong");
    expect(strong.issues).toEqual([]);
  });

  it("hashes and verifies random email tokens & 6-digit numeric OTPs", () => {
    const { rawToken, tokenHash } = generateVerificationToken();
    expect(timingSafeTokenMatch(rawToken, tokenHash)).toBe(true);
    expect(timingSafeTokenMatch(`${rawToken}x`, tokenHash)).toBe(false);

    const otp = generateNumericOtp(6);
    expect(otp.code).toMatch(/^\d{6}$/);
    expect(timingSafeTokenMatch(otp.code, otp.codeHash)).toBe(true);
    expect(timingSafeTokenMatch("000000", otp.codeHash)).toBe(otp.code === "000000");
  });

  it("locks an account for 15 minutes on reaching MAX_FAILED_LOGIN_ATTEMPTS", () => {
    const now = new Date("2026-01-01T10:00:00.000Z");
    const step4 = computeNextLockoutState(MAX_FAILED_LOGIN_ATTEMPTS - 2, now);
    expect(step4.locked).toBe(false);
    expect(step4.lockedUntil).toBeNull();

    const step5 = computeNextLockoutState(MAX_FAILED_LOGIN_ATTEMPTS - 1, now);
    expect(step5.locked).toBe(true);
    expect(step5.lockedUntil).not.toBeNull();
  });

  it("enforces sliding-window auth rate limiting", () => {
    const key = "test-bucket-auth";
    clearAuthRateLimit(key);

    expect(checkAuthRateLimit(key, 2, 60_000).allowed).toBe(true);
    expect(checkAuthRateLimit(key, 2, 60_000).allowed).toBe(true);
    const blocked = checkAuthRateLimit(key, 2, 60_000);
    expect(blocked.allowed).toBe(false);
    expect(blocked.retryAfterSeconds).toBeGreaterThanOrEqual(1);
    clearAuthRateLimit(key);
  });

  it("enrolls and verifies encrypted TOTP 2FA codes", async () => {
    const enrollment = await createTotpEnrollment("citizen@sankalp360.dev");
    expect(enrollment.secret.length).toBeGreaterThanOrEqual(16);
    expect(enrollment.qrDataUrl.startsWith("data:image/png;base64,")).toBe(true);

    const validCode = generateSync({ secret: enrollment.secret });
    expect(verifyTotpCode(enrollment.encryptedSecret, validCode)).toBe(true);
    expect(verifyTotpCode(enrollment.encryptedSecret, "000000")).toBe(false);
  });
});
