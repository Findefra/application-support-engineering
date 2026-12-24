# Synthetic Monitoring Strategy & Fundamentals

## What Synthetic Monitoring Is

Synthetic monitoring (also called active or proactive monitoring) runs scripted checks against your application on a fixed schedule from controlled locations. It does not rely on real user traffic. Probes can be simple HTTP requests, multi-step API transactions, or full browser journeys that click through login, search, cart, and checkout.

## Synthetic vs Real User Monitoring (RUM)

| Dimension | Synthetic | RUM |
|-----------|-----------|-----|
| Traffic source | Scripted bots | Real visitors |
| Timing | Scheduled, always-on | Only when users visit |
| Detection of quiet-hour outages | Excellent | Poor / none |
| Consistency of baseline | High | Variable |
| Coverage | Only what you script | Everything users actually do |
| Real-world fidelity | Approximate | Exact |
| Best use | Availability, SLOs, early warning | Experience prioritization, Core Web Vitals |

**Recommendation**: Run both. Synthetic catches problems first; RUM tells you the real impact and which segments are affected.

## Types of Synthetic Checks

1. **Uptime / Availability** – HTTP(S) or TCP probe. Fast and cheap.
2. **API / Protocol** – Status, body assertions, latency, schema validation.
3. **Browser / Transaction** – Headless browser journeys measuring functional success + performance metrics (LCP, TBT, etc.).
4. **Multi-step Business Transactions** – Complex flows with intermediate assertions (highest value for revenue paths).
5. **CI/CD-integrated** – Same or similar scripts run as pre-deploy smoke and post-deploy verification.

## Prioritization Strategy

Start with 3–5 journeys ranked by **cost of silent failure**:

- Authentication / login / signup
- Core product action (the reason the product exists)
- Revenue path (add-to-cart → checkout → payment)
- Critical downstream APIs

Do not monitor every page. Maintenance cost and alert noise scale faster than coverage value.

## Frequency Guidelines

| Journey Criticality | Suggested Interval |
|---------------------|--------------------|
| Revenue-critical (checkout, payment) | 1–5 minutes |
| Important (login, search, core action) | 5–15 minutes |
| Informational / secondary | 30–60 minutes |

Your interval equals your worst-case detection latency.

## Core Design Principles

- Prefer role-based / accessible-name selectors over brittle CSS classes.
- Use conditional waits (element visible, network response, URL change) instead of fixed sleeps.
- Keep scripts short and focused on the decisive steps.
- Use dedicated synthetic service accounts, never real customer accounts.
- Make steps idempotent or self-cleaning (especially important for orders and payments).
- Tag synthetic traffic so it can be filtered from analytics, billing, and product metrics.
- Run multiple iterations (3 or 5) and take the median to reduce noise.
- Test from multiple geographic locations that match your user base.

## Relationship to Lab Tools and RUM

- **Synthetic** detects that a journey is broken or slow.
- **Lab tools** (WebPageTest, Lighthouse, GTmetrix, Yellow Lab Tools) diagnose *why*.
- **RUM** quantifies how many real users were affected and under which conditions.

Application Support workflows benefit most when all three layers feed into the same incident process.
