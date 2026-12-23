import { describe, it, expect } from "vitest";
import {
  clampTextScale,
  computeHexContrastRatio,
  formatHumanCountdown,
  resolveThemeMode,
  THEME_PALETTES,
} from "@/lib/comfort-tokens";

describe("Calm UI & Eye-Comfort Tokens (T0)", () => {
  it("never uses pure #000000 dark canvas or harsh #FFFFFF on #000000", () => {
    expect(THEME_PALETTES.dark.canvas.toUpperCase()).not.toBe("#000000");
    expect(THEME_PALETTES.dark.surface.toUpperCase()).not.toBe("#000000");
    expect(THEME_PALETTES.dark.textPrimary.toUpperCase()).not.toBe("#FFFFFF");
    expect(THEME_PALETTES.light.canvas.toUpperCase()).toBe("#F5F8FF");
  });

  it("maintains WCAG 2.1 AA >= 4.5:1 contrast across Light, Dark, and Comfort palettes", () => {
    (["light", "dark", "comfort"] as const).forEach((mode) => {
      const p = THEME_PALETTES[mode];
      expect(computeHexContrastRatio(p.textPrimary, p.surface)).toBeGreaterThanOrEqual(7);
      expect(computeHexContrastRatio(p.textPrimary, p.canvas)).toBeGreaterThanOrEqual(7);
      expect(computeHexContrastRatio(p.textSecondary, p.surface)).toBeGreaterThanOrEqual(4.5);
      expect(computeHexContrastRatio(p.textSecondary, p.canvas)).toBeGreaterThanOrEqual(4.5);
      expect(computeHexContrastRatio("#FFFFFF", p.emergencyRed)).toBeGreaterThanOrEqual(4.5);
    });
  });

  it("auto-switches theme by system dark preference and evening/morning hours", () => {
    expect(resolveThemeMode("comfort", { systemPrefersDark: true, hour: 12 })).toBe("comfort");
    expect(resolveThemeMode("auto", { systemPrefersDark: true, hour: 12 })).toBe("dark");
    expect(resolveThemeMode("auto", { systemPrefersDark: false, hour: 21 })).toBe("dark");
    expect(resolveThemeMode("auto", { systemPrefersDark: false, hour: 11 })).toBe("light");
  });

  it("clamps reading text scale between 0.9 and 1.25", () => {
    expect(clampTextScale(0.5)).toBe(0.9);
    expect(clampTextScale(1.1)).toBe(1.1);
    expect(clampTextScale(2.0)).toBe(1.25);
  });

  it("formats countdown durations in plain human-readable terms", () => {
    expect(formatHumanCountdown(3120, "ON_TRACK")).toBe("2 days 4 hours left");
    expect(formatHumanCountdown(45, "DUE_SOON")).toBe("45 min left");
    expect(formatHumanCountdown(-75, "OVERDUE")).toBe("Overdue by 1 hour 15 min");
    expect(formatHumanCountdown(400, "PAUSED")).toBe("Clock paused");
  });
});
