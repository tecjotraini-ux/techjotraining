import { defineConfig } from '@playwright/test';

export default defineConfig({
  testDir: './tests',
  testIgnore: ['**/jest/**'],   // ignore Jest tests folder
  webServer: {
    command: 'npm run dev',     // start your Next.js app
    port: 3000,
    reuseExistingServer: true,
  },
});
