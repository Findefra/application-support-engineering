# E-commerce Checkout Monitoring

Checkout is usually the highest-value synthetic journey. A silent failure here directly costs revenue and generates support tickets.

## Recommended Journey Coverage

Prioritize these steps (adapt to your funnel):

1. Homepage or category page loads
2. Product detail page loads and key elements visible
3. Add to cart succeeds
4. Cart page shows correct item and totals
5. Checkout start (shipping / address step)
6. Payment step reached (stop before real charge)
7. (Optional, carefully) Order confirmation in a fully sandboxed path

**Never complete a real payment** in production synthetics. Use test cards, sandbox gateways, or halt before the final submit.

## Special Considerations for Checkout

- **Idempotency / cleanup** – If a test order is created, have a cleanup step or use a path that never commits.
- **Inventory** – Prefer products that are always in stock or use a dedicated test SKU.
- **Promotions & A/B tests** – Scripts can break when experiments change the DOM. Prefer stable test accounts or feature-flag overrides for synthetic users.
- **Third-party scripts** – Payment providers, fraud tools, and analytics often dominate main-thread time. Monitor their impact separately when possible.
- **Session & cart state** – Clear or isolate cart state between runs so previous runs do not pollute results.

## Suggested Metrics & Assertions

- Functional: each major step succeeds and expected text/elements appear
- Timing: time to first product image (LCP proxy), time to interactive cart, total journey duration
- Hard fails: any step that prevents reaching payment
- Soft fails / warnings: latency above baseline (e.g., +50% or absolute thresholds derived from history)

## Frequency & Locations

- Frequency: 1–5 minutes for the full critical path (or split into faster partial checks)
- Locations: primary revenue regions + at least one secondary region
- Multi-region confirmation before paging on-call

## Alerting Example

- Critical: Cannot reach payment step from ≥2 regions for 2 consecutive runs → page on-call
- Warning: Journey duration > historical p95 for sustained period → Slack
- Info: Single-region transient failure → log only or low-priority channel

## Support Workflow Integration

When a checkout synthetic fails:

1. Capture the failed run (screenshot, HAR, step that broke).
2. Check RUM or recent real orders for corroboration.
3. Correlate with recent deploys, CDN, payment provider status, and third-party tags.
4. Use lab tools (WebPageTest / GTmetrix) on the failing step if performance-related.
5. Record whether synthetic was the first detection source.

## Sample High-Level Playwright Flow (Non-Destructive)

See [sample-scripts.md](sample-scripts.md) for a concrete starting point. Extend it with your specific selectors and stop before payment submission.
