import { describe, expect, it } from "vitest";
import { DOMAIN_FLOOR_ROOMS } from "@/lib/corporate-floor/rooms";

describe("Corporate Floor domain room coverage", () => {
  it("covers all 7 SANKALP 360 operational domains with unique slugs", () => {
    const slugs = DOMAIN_FLOOR_ROOMS.map((r) => r.slug);
    expect(slugs).toEqual([
      "consumer-legal",
      "police-safety",
      "restaurants-cafes",
      "government-civic",
      "education",
      "online-shopping",
      "sre-operations",
    ]);
    expect(new Set(slugs).size).toBe(7);
  });

  it("assigns at least 3 staff desks and a valid default lead per room", () => {
    for (const room of DOMAIN_FLOOR_ROOMS) {
      expect(room.defaultStaff.length).toBeGreaterThanOrEqual(3);
      expect(room.defaultStaff.some((s) => s.name === room.defaultLead)).toBe(true);
      expect(room.teamName.length).toBeGreaterThan(0);
    }
  });
});
