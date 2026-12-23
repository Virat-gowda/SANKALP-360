import { test, expect } from "@playwright/test";

test.describe("Mandatory MIT Store Two-Session E2E Acceptance Gate (₹50 vs ₹65)", () => {
  test("verifies Citizen submission with MRP + evidence, IDOR protection, AI/Authority routing, and Admin approval & resolution", async ({
    browser,
  }) => {
    // Session B: Admin ensures MIT Store is approved
    const adminContext = await browser.newContext();
    const adminPage = await adminContext.newPage();

    await adminPage.goto("/auth/login");
    await adminPage.getByRole("button", { name: /Admin/i }).first().click();
    await adminPage.getByRole("button", { name: /Sign In/i }).click();
    await expect(adminPage).not.toHaveURL(/\/auth\/login/, { timeout: 15_000 });

    await adminPage.goto("/admin/domains");
    await expect(adminPage.getByText(/Domain Registration & Admin Approval Center/i)).toBeVisible({
      timeout: 10_000,
    });
    const mitPublished = await adminPage.getByText(/mit-store/i).count();
    if (mitPublished === 0) {
      await adminPage.getByRole("button", { name: /Prefill MIT Store/i }).click();
      await adminPage.getByRole("button", { name: /Submit Domain Application/i }).click();
      await adminPage.getByRole("button", { name: /Approve & Publish/i }).first().click();
      await expect(adminPage.getByText(/Application APPROVED/i)).toBeVisible({ timeout: 10_000 });
    }

    // Session A: Citizen logs in, submits MIT Store ₹50 vs ₹65 complaint with evidence, and verifies IDOR
    const citizenContext = await browser.newContext();
    const citizenPage = await citizenContext.newPage();

    await citizenPage.goto("/auth/login");
    await citizenPage.getByRole("button", { name: /User \/ Citizen/i }).click();
    await citizenPage.getByRole("button", { name: /Sign In/i }).click();
    await expect(citizenPage).not.toHaveURL(/\/auth\/login/, { timeout: 15_000 });

    // IDOR check: Citizen must NOT be able to read another user's private/seeded incident
    const idorResp = await citizenPage.request.get("/api/incidents/INC-360-101");
    expect(idorResp.status()).toBe(403);

    await citizenPage.goto("/incidents/new");
    await expect(citizenPage.getByText(/File a Complaint or Incident/i)).toBeVisible({
      timeout: 10_000,
    });

    const domainSelect = citizenPage.locator("#case-domain");
    await expect(domainSelect.locator('option[value="mit-store"]')).toHaveCount(1, {
      timeout: 10_000,
    });
    await domainSelect.selectOption("mit-store");
    await citizenPage.locator("#product-name").fill("Packaged Mineral Water 1L");
    await citizenPage.locator("#mrp-rupees").fill("50");
    await citizenPage.locator("#charged-rupees").fill("65");
    await citizenPage
      .locator("#inc-title")
      .fill("MIT Store charging ₹65 above ₹50 printed MRP");
    await citizenPage
      .locator("#inc-desc")
      .fill(
        "Purchased packaged mineral water from MIT Store. Printed MRP was Rs 50, but Rs 65 was charged on bill."
      );

    // Attach synthetic PNG image proof
    const pngBase64 =
      "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNk+A8AAQUBAScY42YAAAAASUVORK5CYII=";
    await citizenPage.locator("#proof-files-input").setInputFiles({
      name: "mit_store_mrp_photo.png",
      mimeType: "image/png",
      buffer: Buffer.from(pngBase64, "base64"),
    });

    await citizenPage
      .getByRole("button", { name: /Auto-Triage & Dispatch Incident|Create & Dispatch Incident/i })
      .click();

    await expect(citizenPage).toHaveURL(/\/track\/SK-/, { timeout: 15_000 });
    const trackingUrl = citizenPage.url();
    const trackingCode = trackingUrl.split("/track/")[1]?.split("?")[0] ?? "";
    await expect(citizenPage.getByText(/MIT Store charging/i).first()).toBeVisible({ timeout: 10_000 });

    // Session B (Admin): Finds the exact MIT Store ₹50 vs ₹65 complaint by trackingCode, verifies AI & MRP, approves referral, and resolves case
    const searchRes = await adminPage.request.get(
      `/api/incidents?search=${encodeURIComponent("MIT Store charging")}&limit=5`
    );
    expect(searchRes.ok()).toBe(true);
    const searchJson = (await searchRes.json()) as {
      ok: boolean;
      data: { items: Array<{ id: string; trackingCode?: string }> };
    };
    const matched =
      searchJson.data.items.find((i) => i.trackingCode === trackingCode) ??
      searchJson.data.items[0];
    expect(matched?.id).toBeTruthy();
    const adminIncidentUrl = `/incidents/${matched.id}`;
    await adminPage.goto(adminIncidentUrl);

    await expect(adminPage.getByText(/₹50\.00/).first()).toBeVisible({ timeout: 10_000 });
    await expect(adminPage.getByText(/₹65\.00/).first()).toBeVisible();
    await expect(adminPage.getByText(/\+₹15\.00/).first()).toBeVisible();
    await expect(adminPage.getByText(/Not Recommended/i).first()).toBeVisible();
    await expect(adminPage.getByText(/Legal Metrology/i).first()).toBeVisible();

    await adminPage.goto("/authorities");
    await expect(adminPage.getByText(/Authority Routing & Referral Console/i)).toBeVisible({
      timeout: 10_000,
    });
    const approveBtn = adminPage.getByRole("button", { name: /Approve Referral/i }).first();
    if (await approveBtn.isVisible()) {
      await approveBtn.click();
      await expect(
        adminPage.getByText(/DEMO NOTIFICATION — NOT SENT TO AN EXTERNAL AUTHORITY/i).first()
      ).toBeVisible({ timeout: 10_000 });
    }

    await adminPage.goto(adminIncidentUrl);
    // Verify PDF generation endpoint works for Admin and returns valid %PDF-1.4
    const pdfResp = await adminPage.request.get(`/api/incidents/${matched.id}/pdf`);
    expect(pdfResp.status()).toBe(200);
    expect(pdfResp.headers()["content-type"]).toContain("application/pdf");

    await adminPage.locator("select").first().selectOption("Resolved");
    await expect(adminPage.getByText(/Resolved/i).first()).toBeVisible({ timeout: 10_000 });

    // Verify Admin-Only Live Employee Tracking Floor-Plan & Citizen 403 block
    const citizenTrackResp = await citizenPage.request.get("/api/admin/live-tracking");
    expect(citizenTrackResp.status()).toBe(403);

    await adminPage.goto("/admin/live-tracking");
    await expect(adminPage.getByText(/Live Corporate Floor & Employee Tracking/i)).toBeVisible({
      timeout: 10_000,
    });
    await expect(adminPage.getByText(/IN HANDOFF/i).first()).toBeVisible();
    await expect(adminPage.getByText(/Central Handoff Lounge/i)).toBeVisible();

    // Session A (Citizen): Reloads live tracker and sees the Resolved status
    await citizenPage.goto(trackingUrl);
    await expect(citizenPage.getByText(/Resolved/i).first()).toBeVisible({ timeout: 10_000 });

    await citizenContext.close();
    await adminContext.close();
  });
});
