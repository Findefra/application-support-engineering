# Performance Metrics Glossary

Common metrics used by website speed and efficiency tools. Application Support Engineers should understand both **lab** (synthetic) and **field** (real-user) data.

## Core Web Vitals (Google)

These are the primary user-experience signals used by Google Search.

| Metric | Full Name | What it measures | Good threshold (75th percentile) |
|--------|-----------|------------------|----------------------------------|
| **LCP** | Largest Contentful Paint | Loading performance – time until the largest visible content element is rendered | ≤ 2.5 s |
| **INP** | Interaction to Next Paint | Responsiveness – latency from user interaction to next paint (replaced FID in 2024) | ≤ 200 ms |
| **CLS** | Cumulative Layout Shift | Visual stability – unexpected layout shifts during load | ≤ 0.1 |

## Supporting Lab Metrics

| Metric | Description | Typical “good” target |
|--------|-------------|-----------------------|
| **FCP** | First Contentful Paint – time to first text or image | ≤ 1.8 s |
| **TTFB** | Time to First Byte – server response time | ≤ 200–800 ms (context dependent) |
| **TBT** | Total Blocking Time – sum of long tasks that block the main thread | ≤ 200 ms |
| **Speed Index** | How quickly the visible portion of the page is populated | Lower is better; context dependent |
| **TTI** | Time to Interactive (legacy) | Often replaced by INP focus |

## Network & Request Metrics

- **DNS lookup time**
- **TCP connect / TLS handshake**
- **Request count** and **page weight** (total bytes)
- **Waterfall** – chronological view of every resource request
- **Cache status** (HIT/MISS) and CDN edge location headers

## Real-World Interpretation Tips for Support

- Field data (CrUX) reflects what real users experienced over ~28 days. Prefer it for “is the site slow for customers?” questions.
- Lab data is controlled and reproducible – best for diagnosing *why* something is slow.
- Always note test location, device (mobile vs desktop), and connection throttle when comparing runs.
- A single slow third-party script or large unoptimized image frequently drives LCP and TBT failures.
