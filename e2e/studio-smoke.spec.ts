import { expect, test, type Page } from "@playwright/test";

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

async function signIn(page: Page) {
  await attachApi(page);
  await page.goto("/login");
  await page.locator("input[name=email]").fill("demo@northband.app");
  await page.locator("input[name=password]").fill("demo12345");
  await page.getByRole("button", { name: "Sign in" }).click();
  await expect(page).toHaveURL(/\/app(?:\/|$)/, { timeout: 20_000 });
}

async function openStudio(page: Page, path: string) {
  await attachApi(page);
  await page.goto(path);
  if (/\/login/.test(page.url()) || (await page.getByRole("heading", { name: "Sign in" }).count())) {
    await signIn(page);
    await page.goto(path);
  }
  await expect(page).toHaveURL(new RegExp(`${path.replace("/", "\\/")}(?:\\?|$)`));
}

async function startListeningPaper(page: Page, title: RegExp) {
  await openStudio(page, "/app/listening");
  const paper = page.getByRole("button", { name: title });
  await expect(paper).toBeVisible({ timeout: 30_000 });
  await paper.click();
  const start = page.getByRole("button", { name: "Start the paper" });
  if (await start.isVisible()) {
    await start.click({ force: true });
  }
}

test.beforeEach(async ({ page }) => {
  await attachApi(page);
});

test("public skip link lands in main", async ({ page }) => {
  await page.goto("/");
  await expect(page.locator("a.skip-link")).toHaveAttribute("href", "#main");
  await expect(page.locator("#main")).toBeVisible();
  await expect(page.getByRole("heading", { level: 1 })).toContainText("See the band");
});

test.describe("login form", () => {
  test.use({ storageState: { cookies: [], origins: [] } });
  test("demo login opens studio", async ({ page }) => {
    await signIn(page);
    await expect(page.locator("#main")).toBeVisible();
    await expect(page.getByRole("heading", { level: 1 })).toContainText("Good");
  });
});

test.describe("authenticated studio", () => {
  test("oast-house exam starts on a booking form", async ({ page }) => {
    await startListeningPaper(page, /Listening — Oast-house form, unique map, classification/);
    await expect(page.getByRole("heading", { name: "Oast-house booking form" })).toBeVisible();
    await expect(page.getByText("Question 1: Surname")).toBeVisible();
  });

  test("cider-press exam starts on an issue table", async ({ page }) => {
    await startListeningPaper(page, /Listening — Cider-press table, unique map, packing flow-chart/);
    await expect(page.getByRole("heading", { name: "West Press — issue times" })).toBeVisible();
    await expect(page.getByText("Question 1: Press 7 first mill")).toBeVisible();
  });

  test("osier-holt exam starts on short answers", async ({ page }) => {
    await startListeningPaper(page, /Listening — Osier-holt short answers, packing flow-chart/);
    await expect(page.getByRole("heading", { name: /Section 1 · Questions 1/ })).toBeVisible();
    await expect(page.getByText("Lead cutter")).toBeVisible();
    await expect(page.getByRole("textbox", { name: "Answer for question 1", exact: true })).toBeVisible();
  });

  test("lime-kiln exam starts on field notes", async ({ page }) => {
    await startListeningPaper(page, /Listening — Lime-kiln notes, unique map, unique matching/);
    await expect(page.getByRole("heading", { name: "Lime-kiln week — field notes" })).toBeVisible();
    await expect(page.getByText("Question 1: Lead burner")).toBeVisible();
  });

  test("reed-fen exam starts on an issue table", async ({ page }) => {
    await startListeningPaper(page, /Listening — Reed-fen table, packing flow-chart/);
    await expect(page.getByRole("heading", { name: "North Fen — issue times" })).toBeVisible();
    await expect(page.getByText("Question 1: Cut 6 first cut")).toBeVisible();
  });

  test("brick-clamp exam starts on a booking form", async ({ page }) => {
    await startListeningPaper(page, /Listening — Brick-clamp form, packing flow-chart/);
    await expect(page.getByRole("heading", { name: "Brick-clamp booking form" })).toBeVisible();
    await expect(page.getByText("Question 1: Surname")).toBeVisible();
  });

  test("peat-bog exam starts on short answers", async ({ page }) => {
    await startListeningPaper(page, /Listening — Peat-bog short answers, unique map/);
    await expect(page.getByRole("heading", { name: /Section 1 · Questions 1/ })).toBeVisible();
    await expect(page.getByText("Lead cutter")).toBeVisible();
    await expect(page.getByRole("textbox", { name: "Answer for question 1", exact: true })).toBeVisible();
  });

  test("charcoal-hearth exam starts on field notes", async ({ page }) => {
    await startListeningPaper(page, /Listening — Charcoal-hearth notes, unique map/);
    await expect(page.getByRole("heading", { name: "Charcoal-hearth week — field notes" })).toBeVisible();
    await expect(page.getByText("Question 1: Lead collier")).toBeVisible();
  });

  test("pilchard-palace exam starts on a booking form", async ({ page }) => {
    await startListeningPaper(page, /Listening — Pilchard-palace form, unique map/);
    await expect(page.getByRole("heading", { name: "Pilchard-palace booking form" })).toBeVisible();
    await expect(page.getByText("Question 1: Surname")).toBeVisible();
  });

  test("slate-quarry exam starts on short answers", async ({ page }) => {
    await startListeningPaper(page, /Listening — Slate-quarry short answers, unique map/);
    await expect(page.getByRole("heading", { name: /Section 1 · Questions 1/ })).toBeVisible();
    await expect(page.getByText("Lead splitter")).toBeVisible();
    await expect(page.getByRole("textbox", { name: "Answer for question 1", exact: true })).toBeVisible();
  });

  test("tin-stream exam starts on an issue table", async ({ page }) => {
    await startListeningPaper(page, /Listening — Tin-stream table, unique map/);
    await expect(page.getByRole("heading", { name: "East Leat — stream times" })).toBeVisible();
    await expect(page.getByText("Question 1: East Leat first stream")).toBeVisible();
  });

  test("academic mock v28 and v29 are published", async ({ page }) => {
    await openStudio(page, "/app/mock");
    await expect(page.getByRole("heading", { name: "Four-skill mock" })).toBeVisible({ timeout: 20_000 });
    const academic = page.getByRole("button", { name: "Academic", exact: true });
    if (await academic.isVisible()) {
      await academic.click();
    }
    await expect(page.getByText("Academic full mock v38")).toBeVisible({ timeout: 20_000 });
    await expect(page.getByText("Academic full mock v37")).toBeVisible();
    await expect(page.getByText("Academic full mock v36")).toBeVisible();
    await expect(page.getByText("Academic full mock v35")).toBeVisible();
    await expect(page.getByText("Academic full mock v34")).toBeVisible();
    await expect(page.getByText("Academic full mock v33")).toBeVisible();
    await expect(page.getByText("Academic full mock v32")).toBeVisible();
    await expect(page.getByText("Academic full mock v31")).toBeVisible();
    await expect(page.getByText("Academic full mock v30")).toBeVisible();
    await expect(page.getByText("Academic full mock v29")).toBeVisible();
    await expect(page.getByText("Academic full mock v28")).toBeVisible();
  });
});
