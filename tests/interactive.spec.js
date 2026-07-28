const { test, expect } = require("@playwright/test");

test("fresh browser loads demo art and supports brush plus undo", async ({ page }) => {
  await page.goto(process.env.ATO_APP_URL || "http://127.0.0.1:8080/");
  await expect(page.locator("body")).toHaveAttribute("data-ato-demo-loaded", "true");
  await expect(page.locator(".tools")).toBeVisible();
  await expect(page.locator(".color-box")).toBeVisible();
  await expect(page.locator(".main-canvas")).toBeVisible();

  const canvas = page.locator(".main-canvas");
  const before = await canvas.evaluate((element) => element.toDataURL());
  await page.locator('[data-tool-id="TOOL_BRUSH"]').click();
  const box = await canvas.boundingBox();
  await page.mouse.move(box.x + 70, box.y + 70);
  await page.mouse.down();
  await page.mouse.move(box.x + 180, box.y + 120, { steps: 8 });
  await page.mouse.up();
  const afterDraw = await canvas.evaluate((element) => element.toDataURL());
  expect(afterDraw).not.toBe(before);

  await page.keyboard.press("ControlOrMeta+z");
  await expect.poll(() => canvas.evaluate((element) => element.toDataURL())).toBe(before);
});
