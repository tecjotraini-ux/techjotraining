import { test, expect, request, APIRequestContext } from '@playwright/test';

test.describe('API Contract: /api/hello', () => {
  let apiContext: APIRequestContext;  // <-- give it the correct type

  test.beforeAll(async ({ baseURL }) => {
    // Use Playwright request context pointing to the running server
    apiContext = await request.newContext({ baseURL: baseURL || 'http://localhost:3000' });
  });

  test('should return success response', async () => {
    const response = await apiContext.get('/api/hello');

    console.log('Response status:', response.status());  // optional logging
    console.log('Response body:', await response.json()); // optional logging

    expect(response.ok()).toBeTruthy();

    const body = await response.json();
    expect(body).toEqual({ message: 'Hello Testing' });
  });
});
