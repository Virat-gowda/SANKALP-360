import { test, expect } from "@playwright/test";
import AxeBuilder from "@axe-core/playwright";

test.describe("Phase T0 Baseline Smoke, Eye-Comfort Themes & Accessibility", () => {
  test("verifies auth login, consumer Home with SOS, /ui-preview themes, /sos, /track, and 360px/1440px axe scans", async ({
    page,
  }) => {
    const consoleErrors: string[] = [];
    const pageErrors: string[] = [];

    page.on("console", (msg) => {
      if (msg.type() === "error") {
        consoleErrors.push(msg.text());
      }
    });
    page.on("pageerror", (err) => {
      pageErrors.push(err.message);
    });

    // Public SOS & Track routes are accessible without login
    await page.goto("/sos");
    await expect(page.getByText(/Immediate Danger\? Call 112 First/i)).toBeVisible();
    await expect(page.getByRole("link", { name: /112/i }).first()).toBeVisible();
    // 3-tap TEST/DEMO SOS drill
    await page.getByRole("button", { name: /Medical/i }).click();
    await page.getByRole("button", { name: /Tap 3: Send TEST\/DEMO SOS Alert/i }).click();
    await expect(page.getByText(/TEST\/DEMO Help Alert Logged/i)).toBeVisible({ timeout: 10_000 });

    await page.goto("/track");
    await expect(page.getByText(/Track Any Case in Real Time/i)).toBeVisible();

    // Verify public /track/[code] strictly hides INTERNAL notes
    await page.goto("/track/SK-2026-360101");
    await expect(page.getByText(/Public View \(Safe Filtered\)/i)).toBeVisible({ timeout: 10_000 });
    await expect(page.getByText(/Live Updates|Reconnecting/i).first()).toBeVisible();
    await expect(page.getByText(/INTERNAL_ONLY_NOTE/i)).toHaveCount(0);

    const publicTrackAxe = await new AxeBuilder({ page })
      .withTags(["wcag2a", "wcag2aa"])
      .analyze();
    expect(
      publicTrackAxe.violations,
      `Public tracker axe violations: ${JSON.stringify(publicTrackAxe.violations, null, 2)}`
    ).toEqual([]);

    await page.goto("/");
    await expect(page).toHaveURL(/\/auth\/login/);

    await page.getByRole("button", { name: /Admin/i }).first().click();
    await page.getByRole("button", { name: /Sign In/i }).click();

    await expect(page).not.toHaveURL(/\/auth\/login/, { timeout: 15_000 });
    await page.setViewportSize({ width: 1440, height: 900 });
    await expect(page.getByRole("link", { name: /Emergency SOS · 112/i })).toBeVisible();
    await expect(page.getByText(/Explore Domains/i).first()).toBeVisible();
    await expect(page.getByText(/My Active Cases/i).first()).toBeVisible();

    // Dual Cosmic Theme Toggle (Sun/Moon) + persistence across reload
    await page.getByRole("button", { name: /Switch to Cosmic Space Dark Mode/i }).click();
    await expect(page.locator("html")).toHaveClass(/dark/);
    await page.reload();
    await expect(page.locator("html")).toHaveClass(/dark/);
    await page.getByRole("button", { name: /Switch to Bright Sky Light Mode/i }).click();
    await expect(page.locator("html")).not.toHaveClass(/dark/);
    await page.waitForTimeout(400);

    const homeAxe = await new AxeBuilder({ page })
      .withTags(["wcag2a", "wcag2aa"])
      .analyze();
    expect(
      homeAxe.violations,
      `Home accessibility violations: ${JSON.stringify(homeAxe.violations, null, 2)}`
    ).toEqual([]);

    // Preview storybook route across Light, Comfort, and Dark modes
    await page.goto("/ui-preview");
    await expect(page.getByText(/Calm Design System/i).first()).toBeVisible();

    await page.getByRole("button", { name: /Comfort Warm/i }).click();
    await expect(page.locator("html")).toHaveClass(/comfort/);
    await page.waitForTimeout(350);
    const comfortAxe = await new AxeBuilder({ page })
      .withTags(["wcag2a", "wcag2aa"])
      .analyze();
    expect(
      comfortAxe.violations,
      `Comfort mode axe violations: ${JSON.stringify(comfortAxe.violations, null, 2)}`
    ).toEqual([]);

    await page.getByRole("button", { name: /Switch to Cosmic Space Dark Mode/i }).click();
    await expect(page.locator("html")).toHaveClass(/dark/);
    await page.waitForTimeout(350);
    const darkAxe = await new AxeBuilder({ page })
      .withTags(["wcag2a", "wcag2aa"])
      .analyze();
    expect(
      darkAxe.violations,
      `Dark mode axe violations: ${JSON.stringify(darkAxe.violations, null, 2)}`
    ).toEqual([]);

    // Toggle Dyslexia-friendly font and revert to Light for clean session
    await page.getByRole("switch", { name: /Toggle Dyslexia-Friendly Font/i }).click();
    await expect(page.locator("html")).toHaveClass(/dyslexic-font/);
    await page.getByRole("switch", { name: /Toggle Dyslexia-Friendly Font/i }).click();
    await page.getByRole("button", { name: /Switch to Bright Sky Light Mode/i }).click();

    await page.goto("/profile");
    await expect(page.getByText(/Two-Factor Auth/i).first()).toBeVisible();

    await page.goto("/incidents");
    await expect(page.getByText(/INC-360/i).first()).toBeVisible({ timeout: 15_000 });

    // Authenticated staff tracker view sees INTERNAL notes + composer
    await page.goto("/track/SK-2026-360101");
    await expect(page.getByText(/Staff View \(Public \+ Internal\)/i)).toBeVisible({
      timeout: 10_000,
    });
    await expect(page.getByText(/INTERNAL_ONLY_NOTE/i).first()).toBeVisible();
    await expect(page.getByText(/Post Live Timeline Update/i)).toBeVisible();

    // T2-T8: Control Room, Extension Queue, Notifications Outbox & Emergency Console
    await page.goto("/control-room");
    await expect(page.getByText(/Operations Control Room/i)).toBeVisible({ timeout: 10_000 });
    await expect(page.getByText(/System Clock:/i)).toBeVisible();

    await page.goto("/admin/extensions");
    await expect(page.getByText(/Extension Requests Inbox/i)).toBeVisible({ timeout: 10_000 });
    await expect(page.getByText(/AI-Generated Advisory Assessment/i).first()).toBeVisible();

    await page.goto("/notifications");
    await expect(page.getByText(/Delivery Notifications & DLT SMS Outbox/i)).toBeVisible({ timeout: 10_000 });
    await expect(page.getByText(/India TRAI DLT SMS Template Registry/i)).toBeVisible();

    await page.goto("/emergency/console");
    await expect(page.getByText(/Emergency Responder Console/i)).toBeVisible({ timeout: 10_000 });

    await page.goto("/demo-guide");
    await expect(page.getByText(/Live Database, Encryption Proof & Judge Q&A/i)).toBeVisible({
      timeout: 10_000,
    });
    await expect(page.getByText(/sample_receipt_proof\.png/i).first()).toBeVisible({ timeout: 10_000 });

    // Corporate Floor & Workflow Studio across all 7 domains
    await page.goto("/corporate-floor");
    await expect(page.getByText(/Corporate Floor & Work Tracking/i)).toBeVisible({ timeout: 10_000 });
    await page.getByRole("button", { name: /Seed 7-Domain Floor Dataset/i }).click();
    await expect(page.getByText(/Seeded 12 active cases & staff desks across all 7 domains/i)).toBeVisible({
      timeout: 10_000,
    });
    await expect(page.getByText(/Central Handoff & Escalation Lounge/i)).toBeVisible();
    await expect(page.getByText(/Consumer & Legal/i).first()).toBeVisible();
    await expect(page.getByText(/SK-2026-360903/i).first()).toBeVisible();
    const floorAxe = await new AxeBuilder({ page })
      .withTags(["wcag2a", "wcag2aa"])
      .analyze();
    expect(
      floorAxe.violations,
      `Corporate Floor axe violations: ${JSON.stringify(floorAxe.violations, null, 2)}`
    ).toEqual([]);

    await page.goto("/workflow-studio");
    await expect(page.getByText(/Automation Node Canvas & Pipeline Telemetry/i)).toBeVisible({
      timeout: 10_000,
    });
    await expect(page.getByText(/1\. Intake & Webhook Trigger/i).first()).toBeVisible();
    const studioAxe = await new AxeBuilder({ page })
      .withTags(["wcag2a", "wcag2aa"])
      .analyze();
    expect(
      studioAxe.violations,
      `Workflow Studio axe violations: ${JSON.stringify(studioAxe.violations, null, 2)}`
    ).toEqual([]);

    // Dynamic Domain Registry (MIT Store), AI Workforce & Authority Routing
    await page.goto("/admin/domains");
    await expect(page.getByText(/Domain Registration & Admin Approval Center/i)).toBeVisible({
      timeout: 10_000,
    });
    await page.getByRole("button", { name: /Prefill MIT Store/i }).click();
    await page.getByRole("button", { name: /Submit Domain Application/i }).click();
    await expect(page.getByText(/Submitted domain application for "MIT Store"/i)).toBeVisible({
      timeout: 10_000,
    });
    await page.getByRole("button", { name: /Approve & Publish/i }).first().click();
    await expect(page.getByText(/Application APPROVED/i)).toBeVisible({ timeout: 10_000 });
    const domainsAxe = await new AxeBuilder({ page })
      .withTags(["wcag2a", "wcag2aa"])
      .analyze();
    expect(
      domainsAxe.violations,
      `Admin Domains axe violations: ${JSON.stringify(domainsAxe.violations, null, 2)}`
    ).toEqual([]);

    await page.goto("/ai-workforce");
    await expect(page.getByText(/AI Employee Management & Chat Center/i)).toBeVisible({
      timeout: 10_000,
    });
    await expect(page.getByText(/Aditi Sharma/i).first()).toBeVisible();
    await page.getByRole("textbox", { name: /Message/i }).fill("Analyze MIT Store compliance status");
    await page.getByRole("button", { name: /^Send$/i }).click();
    await expect(page.getByText(/AI-RECOMMENDED|AI-GENERATED/i).first()).toBeVisible({
      timeout: 15_000,
    });
    const workforceAxe = await new AxeBuilder({ page })
      .withTags(["wcag2a", "wcag2aa"])
      .analyze();
    expect(
      workforceAxe.violations,
      `AI Workforce axe violations: ${JSON.stringify(workforceAxe.violations, null, 2)}`
    ).toEqual([]);

    await page.goto("/authorities");
    await expect(page.getByText(/Authority Routing & Referral Console/i)).toBeVisible({
      timeout: 10_000,
    });
    const authoritiesAxe = await new AxeBuilder({ page })
      .withTags(["wcag2a", "wcag2aa"])
      .analyze();
    expect(
      authoritiesAxe.violations,
      `Authorities axe violations: ${JSON.stringify(authoritiesAxe.violations, null, 2)}`
    ).toEqual([]);

    // Mobile responsive check (360px viewport)
    await page.setViewportSize({ width: 360, height: 800 });
    await page.goto("/");
    const bottomNav = page.getByRole("navigation", { name: /Mobile bottom navigation/i });
    await expect(bottomNav).toBeVisible();
    await expect(bottomNav.getByText("SOS")).toBeVisible();
    await expect(bottomNav.getByText("Track")).toBeVisible();

    const hasOverflow = await page.evaluate(
      () => document.documentElement.scrollWidth > window.innerWidth + 1
    );
    expect(hasOverflow).toBe(false);

    const mobileAxe = await new AxeBuilder({ page })
      .withTags(["wcag2a", "wcag2aa"])
      .analyze();
    expect(
      mobileAxe.violations,
      `Mobile 360px axe violations: ${JSON.stringify(mobileAxe.violations, null, 2)}`
    ).toEqual([]);

    expect(pageErrors).toEqual([]);
    expect(consoleErrors).toEqual([]);
  });

  test("supports public registration + email verification via Dev Outbox", async ({ page }) => {
    const uniqueEmail = `phase_t0_${Date.now()}@sankalp360.dev`;
    await page.goto("/auth/register");

    await page.getByLabel(/Full Name/i).fill("Meera Citizen");
    await page.getByLabel(/Email Address/i).fill(uniqueEmail);
    await page.getByLabel(/Strong Password/i).fill("Sankalp@2026!");
    await page.getByRole("checkbox").check();
    await page.getByRole("button", { name: /Create Account/i }).click();

    await expect(page.getByText(/Account created/i)).toBeVisible({ timeout: 10_000 });
    await page.getByRole("link", { name: /Open Dev Outbox/i }).click();

    await expect(page.getByText(uniqueEmail).first()).toBeVisible();
    await page.getByRole("link", { name: /Open Verification Link/i }).first().click();

    await expect(page.getByText(new RegExp(`Email verified \\(${uniqueEmail}\\)`, "i"))).toBeVisible({
      timeout: 10_000,
    });
  });

  test("allows Citizen / User quick login to file a complaint with location and view live tracker", async ({
    page,
  }) => {
    await page.goto("/auth/login");
    await page.getByRole("button", { name: /User \/ Citizen/i }).click();
    await page.getByRole("button", { name: /Sign In/i }).click();

    await expect(page).not.toHaveURL(/\/auth\/login/, { timeout: 15_000 });
    await page.goto("/incidents/new");
    await expect(page.getByText(/File a Complaint or Incident/i)).toBeVisible({ timeout: 10_000 });
    await expect(page.getByText(/Location & Live GPS/i)).toBeVisible();

    // MIT Store Over-MRP end-to-end flow: select MIT Store (if approved) or consumer-legal, fill ₹50 MRP vs ₹65 charged, submit
    const domainSelect = page.locator("#case-domain");
    const hasMitStore = (await domainSelect.locator('option[value="mit-store"]').count()) > 0;
    if (hasMitStore) {
      await domainSelect.selectOption("mit-store");
    }
    await page.locator("#product-name").fill("Packaged Mineral Water");
    await page.locator("#mrp-rupees").fill("50");
    await page.locator("#charged-rupees").fill("65");
    await page.locator("#inc-title").fill("MIT Store selling packaged water above printed MRP");
    await page
      .locator("#inc-desc")
      .fill(
        "Purchased packaged water bottle. Printed MRP was Rs 50, but store charged Rs 65 at billing counter."
      );
    await page
      .getByRole("button", { name: /Auto-Triage & Dispatch Incident|Create & Dispatch Incident/i })
      .click();
    await expect(page).toHaveURL(/\/incidents\/|\/track\//, { timeout: 15_000 });
  });
});
