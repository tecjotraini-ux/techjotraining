import { test, expect } from '@playwright/test';

test('homepage has title', async ({ page }) => {
  await page.goto('http://localhost:3000'); // your running Next.js app
  await expect(page).toHaveTitle(/Create/); // update to match actual title
});
