# Alerting Patterns for Synthetic Monitoring

Poor alerting turns synthetic monitoring into noise. Good alerting makes it trusted.

## Core Principles

1. **Require consecutive failures** – 2 or 3 failures in a row before firing critical alerts.
2. **Multi-region confirmation** – For critical journeys, require failure from ≥2 locations before paging.
3. **Separate severity** – Critical (on-call / PagerDuty) vs Warning (Slack / email).
4. **Support maintenance windows** – Automatically suppress or silence during known deploys.
5. **Include diagnostic context** – Screenshots, HAR, last successful run, affected locations.

## Recommended Alert Routing

| Check Type | Severity | Destination | Extra Conditions |
|------------|----------|-------------|------------------|
| Checkout / Payment failure | Critical | PagerDuty / on-call | 2 consecutive + 2 regions |
| Login failure | Critical | PagerDuty / on-call | 2 consecutive + 2 regions |
| Core product action failure | High | Primary Slack + optional page | 2 consecutive |
| Elevated latency (below hard fail) | Warning | Slack channel | Sustained for N runs |
| Secondary page / non-critical API | Warning / Info | Slack or ticket only | — |

## Reducing False Positives

- Use median of 3 runs instead of a single run.
- Ignore single-location blips for non-global outages.
- Tune thresholds from historical baselines, not arbitrary numbers.
- Exclude synthetic traffic from product analytics so business metrics stay clean.
- Review flaky checks weekly and fix selectors or waits before they train the team to ignore alerts.

## Useful Alert Payload Contents

- Journey name and step that failed
- Locations that failed vs passed
- Timestamp of last success
- Screenshot or filmstrip link
- HAR / waterfall link
- Direct link to the check run and related APM traces (if integrated)

## Integration Tips

- Connect critical alerts to your existing on-call rotation and runbooks.
- Add a “synthetic failure” label or component in your incident system.
- After resolution, record whether the synthetic check was the first detection source—this builds trust in the system over time.

## Anti-Patterns to Avoid

- Alerting on every single failed run
- Using the same channel for critical and informational noise
- No ownership of flaky scripts
- Thresholds that fire constantly during normal peak load
- Forgetting to pause checks during planned maintenance
