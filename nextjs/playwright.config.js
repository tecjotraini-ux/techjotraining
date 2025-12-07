import { defineConfig } from '@playwright/test';

export default defineConfig({
  testDir: './tests',
  testIgnore: ['**/jest/**'], // ignore Jest tests
  webServer: {
    command: 'npm run dev',    // starts your Next.js app
    port: 3000,                // must match the URL your tests use
    reuseExistingServer: true, // if already running, use it
  },
  use: {
    baseURL: 'http://localhost:3000',
  },
});
