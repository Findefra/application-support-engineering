# Sample Synthetic Monitoring Scripts

Examples for common journeys. Adapt selectors, URLs, and assertions to your application. Prefer role-based or data-testid selectors for stability.

## Playwright (Browser Journey) – Login + Core Action

```javascript
// checkly or standalone Playwright example
import { test, expect } from '@playwright/test';

test('login and reach dashboard', async ({ page }) => {
  await page.goto('https://app.example.com/login');

  await page.getByLabel('Email').fill(process.env.SYNTH_USER);
  await page.getByLabel('Password').fill(process.env.SYNTH_PASS);
  await page.getByRole('button', { name: 'Sign in' }).click();

  // Wait for a reliable post-login signal
  await expect(page.getByRole('heading', { name: 'Dashboard' })).toBeVisible({ timeout: 15000 });

  // Optional performance assertion (requires additional setup)
  // const lcp = await page.evaluate(() => window.performance...);
});
```

## Playwright – Simplified Checkout Smoke (Non-Destructive)

```javascript
test('add to cart and reach checkout (no payment)', async ({ page }) => {
  await page.goto('https://shop.example.com/products/demo-item');

  await page.getByRole('button', { name: 'Add to cart' }).click();
  await page.getByRole('link', { name: 'Cart' }).click();

  await expect(page.getByText('Demo Item')).toBeVisible();
  await page.getByRole('button', { name: 'Proceed to checkout' }).click();

  // Stop before real payment – assert we reached the payment step
  await expect(page.getByRole('heading', { name: /Payment|Checkout/i })).toBeVisible();
});
```

**Important**: Never complete a real charge. Use test payment tokens, a sandbox gateway, or stop before the final submit. Clean up any test orders if created.

## k6 – API Health + Latency Check

```javascript
import http from 'k6/http';
import { check, sleep } from 'k6';

export const options = {
  vus: 1,
  iterations: 3, // multiple runs for median-like stability
};

export default function () {
  const res = http.get('https://api.example.com/health');

  check(res, {
    'status is 200': (r) => r.status === 200,
    'response time < 500ms': (r) => r.timings.duration < 500,
    'body contains healthy': (r) => r.body.includes('healthy'),
  });

  sleep(1);
}
```

## k6 – Multi-step API Transaction

```javascript
import http from 'k6/http';
import { check } from 'k6';

export default function () {
  // 1. Authenticate
  const login = http.post('https://api.example.com/auth/login', JSON.stringify({
    email: __ENV.SYNTH_USER,
    password: __ENV.SYNTH_PASS,
  }), { headers: { 'Content-Type': 'application/json' } });

  check(login, { 'login status 200': (r) => r.status === 200 });
  const token = login.json('token');

  // 2. Call protected endpoint
  const res = http.get('https://api.example.com/v1/orders/summary', {
    headers: { Authorization: `Bearer ${token}` },
  });

  check(res, {
    'orders status 200': (r) => r.status === 200,
    'has expected fields': (r) => r.json('total') !== undefined,
  });
}
```

## Best Practices for Scripts

- Store credentials in the tool’s secrets manager or environment variables, never in source.
- Use dedicated synthetic accounts with least privilege.
- Assert on outcomes (visible text, URL, API fields), not just “page loaded”.
- Capture screenshots, console logs, and HAR on failure when the platform supports it.
- Keep journeys short; long scripts are harder to maintain and more flaky.
- Version scripts in Git and review changes in PRs when using monitoring-as-code tools.
