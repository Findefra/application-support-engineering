# Dotcom-Tools Website Speed Test

**URL**: https://www.dotcom-tools.com/website-speed-test  
**Best for**: Real-browser multi-location tests with filmstrip, waterfall, and Core Web Vitals  
**Cost**: Free tests (up to several locations with an account); paid for higher volume and monitoring

## How to Use

1. Go to the Website Speed Test page.
2. Enter the URL and select up to several locations (free tier) plus device and throttling options.
3. Run the test.
4. Review load time, Lighthouse scores, Core Web Vitals, full waterfall, filmstrip/video, and screenshots from each location.

## Key Metrics Provided

- Load time, TTFB, LCP, CLS, TBT, FCP, Speed Index
- Lighthouse performance scores
- Per-location waterfalls and filmstrips
- Request-level timing (DNS, connect, TLS, wait, download)
- Console errors and failed requests

## Real-World Example

**Scenario**: Need a side-by-side comparison of the same page from North America, Europe, and Asia with visual proof.

1. Run Dotcom-Tools with three locations selected.
2. Filmstrips show the Asian location is visually complete much later; waterfall confirms high TTFB for the main document and several static assets.
3. Share the multi-location report with the CDN/infrastructure team.
4. After CDN expansion or origin optimization, re-run the identical test configuration to demonstrate improvement.

**Support tip**: Useful when stakeholders want both numbers and visual evidence of regional differences.
