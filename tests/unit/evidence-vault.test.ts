import { describe, it, expect, beforeAll } from "vitest";
import {
  classifyEvidenceKind,
  computeSha256Hex,
  decryptEvidenceBuffer,
  encryptEvidenceBuffer,
  runAdvisoryEvidenceAnalysis,
} from "@/lib/evidence/vault";

beforeAll(() => {
  process.env.DATABASE_URL ??= "file:./dev.db";
  process.env.AUTH_SECRET ??= "test-auth-secret-at-least-16-chars-long";
});

describe("Encrypted Evidence Vault & Integrity", () => {
  it("encrypts and decrypts arbitrary binary proof with AES-256-GCM and verifies SHA-256", () => {
    const original = Buffer.from("FAKE_PNG_OR_VIDEO_PROOF_BYTES_123456789", "utf8");
    const originalHash = computeSha256Hex(original);
    const encrypted = encryptEvidenceBuffer(original);

    // Ciphertext must not contain plaintext
    expect(encrypted.includes(original)).toBe(false);
    expect(encrypted.length).toBeGreaterThan(original.length);

    const decrypted = decryptEvidenceBuffer(encrypted);
    expect(computeSha256Hex(decrypted)).toBe(originalHash);
    expect(decrypted.toString("utf8")).toBe(original.toString("utf8"));
  });

  it("rejects tampered ciphertext via AES-256-GCM authentication tag", () => {
    const original = Buffer.from("important-court-receipt-bytes", "utf8");
    const encrypted = encryptEvidenceBuffer(original);
    // Flip a byte in the ciphertext
    encrypted[encrypted.length - 1] ^= 0xff;
    expect(() => decryptEvidenceBuffer(encrypted)).toThrow();
  });

  it("classifies proof kinds and generates advisory-only analysis without claiming genuine/fake", () => {
    expect(classifyEvidenceKind("video/mp4", "dashcam.mp4")).toBe("VIDEO");
    expect(classifyEvidenceKind("image/jpeg", "hotel_bill.jpg")).toBe("BILL");
    expect(classifyEvidenceKind("application/pdf", "notice.pdf")).toBe("PDF");

    const report = runAdvisoryEvidenceAnalysis({
      originalName: "whatsapp_edited_bill.png",
      mimeType: "image/png",
      sizeBytes: 256,
      sha256: "abcdef0123456789",
      evidenceKind: "BILL",
    });

    expect(report.aiGenerated).toBe(true);
    expect(report.riskLevel).toBe("MEDIUM");
    expect(report.disclaimer.toLowerCase()).toContain("advisory");
  });
});
