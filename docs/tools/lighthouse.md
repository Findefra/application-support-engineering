# Lighthouse & Chrome DevTools

**URL**: Built into Chrome (DevTools → Lighthouse) or https://developer.chrome.com/docs/lighthouse  
**Best for**: Local testing, staging/authenticated pages, CI integration  
**Cost**: Completely free / open source

## How to Use

### In Chrome
1. Open the page (can be localhost or behind login).
2. Open DevTools (F12) → **Lighthouse** tab.
3. Select categories (Performance, Accessibility, Best Practices, SEO).
4. Choose device (Mobile/Desktop) and click **Analyze page load**.

### CLI / CI
```bash
npm install -g lighthouse
lighthouse https://example.com --view
# or integrate Lighthouse CI into pipelines
```

### Performance Panel
Use the **Performance** tab to record a session, inspect the flame chart, long tasks, and layout shifts in detail.

## Key Metrics Provided

- Performance score (weighted: TBT 30%, LCP 25%, CLS 25%, FCP 10%, Speed Index 10% in recent versions)
- LCP, FCP, TBT, CLS, Speed Index
- Opportunities and Diagnostics identical to PageSpeed Insights lab section
- Full accessibility, best-practices, and SEO audits
- Trace data for deep main-thread analysis

## Real-World Example

**Scenario**: A feature branch is slow only on staging (behind VPN/login). Public tools cannot reach it.

1. Open the staging URL in Chrome while authenticated.
2. Run Lighthouse (or record a Performance profile).
3. Report shows high TBT caused by a large synchronous JavaScript bundle that was recently added.
4. **Action**: Code-split the new feature, mark non-critical scripts as `defer`/`async`, and verify with another Lighthouse run on the same branch.
5. Once the lab score improves, merge and re-validate with public tools after deploy.

**Support tip**: Lighthouse is the engine behind PageSpeed Insights lab data. Learning to read its opportunities list translates directly to public tool reports.
