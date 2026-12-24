# CI/CD Integration for Synthetic Monitoring

The highest-leverage synthetic strategy runs the same (or closely related) checks in three contexts:

1. **Pre-deploy** – block or warn on regressions before production
2. **Post-deploy** – immediate smoke verification after release
3. **Continuous production** – ongoing scheduled monitoring

## Goals

- Catch broken journeys before users see them
- Reduce mean time to detect post-release issues
- Keep production monitors and CI checks aligned so they do not drift

## Recommended Pattern

### 1. Monitoring-as-Code

Store Playwright, k6, or equivalent scripts in the application (or infrastructure) repository. Review changes via pull requests. Deploy monitor configuration alongside or immediately after application changes.

Tools that excel here: Checkly, Grafana k6, Datadog Synthetics (via Terraform/API).

### 2. Pre-Deploy / Staging Checks

- Run the critical journey suite against staging or ephemeral preview environments
- Fail the pipeline (or require manual approval) on hard functional failures
- Optionally gate on performance budgets (e.g., LCP or journey duration thresholds)

### 3. Post-Deploy Smoke

Immediately after production deployment:

- Trigger the same critical journeys against production
- Use a short timeout window (e.g., 5–10 minutes)
- On failure: automatic rollback (if your pipeline supports it) or immediate page of the release owner / on-call

### 4. Continuous Production Monitors

The scheduled production checks remain the long-term safety net. Keep them slightly more resilient (multi-region, consecutive failures) than the aggressive post-deploy smoke.

## Example Pipeline Stages

```text
Build → Unit/Integration Tests → Staging Synthetic Suite → Deploy to Prod → Post-Deploy Synthetic Smoke → Continuous Production Monitors
```

## Implementation Tips

- Reuse the same script source for CI and production monitors to avoid divergence
- Pass environment-specific base URLs and credentials via CI secrets
- Tag CI runs clearly so they do not pollute production dashboards or alert history
- For performance assertions in CI, prefer relative budgets or lab metrics that are stable under controlled conditions
- Make post-deploy smoke fast and focused on the highest-risk paths only

## Handling Auth and Test Data in CI

- Use dedicated synthetic or CI service accounts
- Prefer short-lived tokens where possible
- Ensure test data setup/teardown is reliable; flaky data setup is a common source of pipeline noise

## Observability Linkage

When a post-deploy synthetic fails, the ideal flow is:

1. Pipeline or monitor surfaces the failure
2. Link to the exact run (screenshot, HAR, trace)
3. Correlate with the deploy commit / change set
4. On-call or release owner investigates with APM + logs already in context

## Starting Small

If full monitoring-as-code feels heavy:

1. Begin with continuous production monitors only
2. Add a simple post-deploy trigger of the same checks
3. Later promote the scripts into the repo and add pre-deploy staging runs

This progressive approach still delivers most of the value while limiting initial complexity.
