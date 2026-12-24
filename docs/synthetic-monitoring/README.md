# Synthetic Monitoring

Proactive, scripted checks that simulate user journeys and API calls on a schedule. Essential for Application Support, SRE, and platform teams to detect issues before real users are impacted.

## Pages in this section

| Page | Description |
|------|-------------|
| [Strategy & Fundamentals](strategy.md) | Core concepts, synthetic vs RUM, types of checks, prioritization |
| [Tool Comparison](tool-comparison.md) | 2026 landscape of synthetic monitoring platforms |
| [Sample Scripts](sample-scripts.md) | Playwright and k6 examples for common journeys |
| [Alerting Patterns](alerting.md) | Reducing noise, multi-region confirmation, routing |
| [Implementation Checklist](checklist.md) | Practical rollout and ongoing operations checklist |
| [E-commerce Checkout Monitoring](ecommerce-checkout.md) | Specialized strategy for revenue-critical flows |
| [Multi-Region Strategies](multi-region.md) | Global coverage, false-positive reduction, latency baselines |
| [CI/CD Integration](cicd-integration.md) | Pre-deploy, post-deploy, and continuous production checks |

## Quick Start Recommendation

1. Identify 3–5 critical journeys (login, core action, checkout).
2. Script them with robust selectors and assertions.
3. Run from multiple locations with conservative frequency.
4. Require consecutive failures + multi-region confirmation before alerting.
5. Correlate failures with APM/logs and filter synthetic traffic from analytics.

See the individual pages for detailed guidance.
