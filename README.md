# Application Support Engineering

Knowledge base for Application Support Engineers focused on website performance, speed, efficiency, and low transaction/response times.

## Website Performance Testing Tools

This repository documents leading online tools that analyze website speed, efficiency, request processing, and Core Web Vitals. Each tool has a dedicated page covering:

- How to use it
- Key metrics provided
- Real-world examples and interpretation

### Core Tools Covered

| Tool | Best For | Free Tier | Link |
|------|----------|-----------|------|
| [Google PageSpeed Insights](docs/tools/pagespeed-insights.md) | Field + Lab data, Core Web Vitals | Fully free | [pagespeed.web.dev](https://pagespeed.web.dev/) |
| [GTmetrix](docs/tools/gtmetrix.md) | Waterfalls, monitoring, actionable reports | Limited free | [gtmetrix.com](https://gtmetrix.com/) |
| [WebPageTest](docs/tools/webpagetest.md) | Deep diagnostics, filmstrips, multi-location | Free allowance | [webpagetest.org](https://www.webpagetest.org/) |
| [Pingdom Tools](docs/tools/pingdom.md) | Simple speed grades + uptime monitoring | Free one-off tests | [tools.pingdom.com](https://tools.pingdom.com/) |
| [Lighthouse / Chrome DevTools](docs/tools/lighthouse.md) | Local/CI audits, staging sites | Fully free | Built into Chrome |
| [Yellow Lab Tools](docs/tools/yellow-lab-tools.md) | Front-end quality, DOM/CSS/JS complexity | Fully free / OSS | [yellowlab.tools](https://yellowlab.tools/) |
| [KeyCDN Tools](docs/tools/keycdn-tools.md) | Single-asset TTFB, multi-location latency | Fully free | [tools.keycdn.com](https://tools.keycdn.com/) |
| [SpeedVitals](docs/tools/speedvitals.md) | Lab + RUM + TTFB multi-location | Free plan | [speedvitals.com](https://speedvitals.com/) |
| [DebugBear](docs/tools/debugbear.md) | Continuous CWV monitoring for teams | Trial / paid | [debugbear.com](https://www.debugbear.com/) |
| [Dotcom-Tools](docs/tools/dotcom-tools.md) | Multi-location real browser tests | Free with account | [dotcom-tools.com](https://www.dotcom-tools.com/) |

### Quick Start for Support Engineers

1. **Baseline a complaint**: Run PageSpeed Insights (field data) + WebPageTest or GTmetrix (waterfall).
2. **Reproduce regionally**: Use KeyCDN Performance Test or WebPageTest multi-location.
3. **Front-end quality**: Yellow Lab Tools for DOM/JS/CSS bloat.
4. **Ongoing monitoring**: GTmetrix, Pingdom, SpeedVitals, or DebugBear.
5. **Local/CI**: Lighthouse CLI or Chrome DevTools Performance panel.

### Key Metrics Glossary

See [docs/metrics.md](docs/metrics.md) for definitions of LCP, INP, CLS, TTFB, FCP, TBT, Speed Index, and more.

### Contribution

PRs welcome for additional tools, updated examples, or playbooks for common Application Support scenarios (slow checkout, regional latency, third-party script regressions, etc.).
