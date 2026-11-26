import { expect, test as setup, type Page } from "@playwright/test";
import { mkdirSync } from "node:fs";

const API = (process.env.PLAYWRIGHT_API_URL || "http://localhost:8000").replace(/\/$/, "");

async function attachApi(page: Page) {
  if (API === "http://localhost:8000" || API === "http://127.0.0.1:8000") return;
  await page.route("http://localhost:8000/**", async (route) => {
    const url = route.request().url().replace("http://localhost:8000", API);
    const response = await route.fetch({
      url,
      headers: {
        ...route.request().headers(),
        origin: "http://localhost:3000",
        referer: "http://localhost:3000/",
      },
    });
    await route.fulfill({ response });
  });
}

setup("authenticate demo user", async ({ page }) => {
  mkdirSync("e2e/.auth", { recursive: true });
  await attachApi(page);
  await page.goto("/login");
  await page.locator("input[name=email]").fill("demo@northband.app");
  await page.locator("input[name=password]").fill("demo12345");
  await page.getByRole("button", { name: "Sign in" }).click();
  await expect(page).toHaveURL(/\/app(?:\/|$)/, { timeout: 20_000 });
  await page.context().storageState({ path: "e2e/.auth/user.json" });
});
