import { describe, it, expect, vi, beforeEach } from "vitest";

const authMock = vi.fn();

vi.mock("@/lib/auth", () => ({
  auth: () => authMock(),
}));

import { requireAuth, requireRole } from "@/lib/rbac";

describe("Server-side RBAC Guard", () => {
  beforeEach(() => {
    authMock.mockReset();
  });

  it("returns 401 UNAUTHORIZED when no session exists", async () => {
    authMock.mockResolvedValueOnce(null);
    const res = await requireAuth();
    expect(res.ok).toBe(false);
    if (!res.ok) {
      expect(res.response.status).toBe(401);
      const body = await res.response.json();
      expect(body.ok).toBe(false);
      expect(body.error.code).toBe("UNAUTHORIZED");
    }
  });

  it("returns 403 FORBIDDEN when OBSERVER attempts ADMIN/RESPONDER mutation", async () => {
    authMock.mockResolvedValueOnce({
      user: { id: "u-obs", email: "observer@sankalp360.dev", name: "Observer", role: "OBSERVER" },
    });
    const res = await requireRole(["ADMIN", "RESPONDER"]);
    expect(res.ok).toBe(false);
    if (!res.ok) {
      expect(res.response.status).toBe(403);
      const body = await res.response.json();
      expect(body.error.code).toBe("FORBIDDEN");
    }
  });

  it("allows RESPONDER when ADMIN or RESPONDER is permitted", async () => {
    authMock.mockResolvedValueOnce({
      user: {
        id: "u-resp",
        email: "responder@sankalp360.dev",
        name: "Responder",
        role: "RESPONDER",
        team: "SecOps",
      },
    });
    const res = await requireRole(["ADMIN", "RESPONDER"]);
    expect(res.ok).toBe(true);
    if (res.ok) {
      expect(res.ctx.userId).toBe("u-resp");
      expect(res.ctx.role).toBe("RESPONDER");
    }
  });
});
