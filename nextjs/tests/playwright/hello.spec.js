import { test, expect } from '@playwright/test';

test('homepage has title', async ({ page }) => {
  await page.goto('/'); // baseURL from config = http://localhost:3000
  await expect(page).toHaveTitle(/Next/); // update regex according to your page title
});
