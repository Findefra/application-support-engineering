# GTmetrix

**URL**: https://gtmetrix.com/  
**Best for**: Readable waterfalls, structure analysis, historical tracking and cheap monitoring  
**Cost**: Free tests with limits; paid plans from ~$5–6/month

## How to Use

1. Visit https://gtmetrix.com/
2. Enter the URL.
3. (Optional, logged-in) Choose test location, browser, connection speed, and device simulation.
4. Click **Test your site**.
5. Review the Summary, Performance, Structure, Waterfall, Video/Filmstrip, and History tabs.

Paid plans unlock more locations, scheduled tests, alerts, and longer history.

## Key Metrics Provided

- **GTmetrix Grade** (Performance + Structure)
- Lighthouse-based Performance score
- Core Web Vitals (LCP, TBT/INP proxy, CLS)
- Fully Loaded Time, Total Page Size, Requests
- Detailed waterfall with timing breakdown (DNS, connect, SSL, TTFB, content download)
- Filmstrip / video of visual load
- Structure recommendations ranked by impact
- Historical charts and alerts (paid)

## Real-World Example

**Scenario**: After a marketing release that added a new analytics tag and a chat widget, support starts receiving “site is slower” tickets.

1. Run GTmetrix on the homepage before and after the release (or use History if monitoring was already enabled).
2. Waterfall shows the new chat script blocking the main thread for ~400 ms and the analytics tag making 3 additional third-party requests.
3. Structure score drops due to “Defer parsing of JavaScript” and “Minimize main-thread work”.
4. **Action**: Move chat widget to load on user interaction or after `window.load`; combine or defer the analytics tags.
5. Re-test: Fully Loaded Time improves by ~1.2 s on mobile simulation; LCP and TBT return to previous levels.

**Support tip**: Always record the test location and connection profile used so results are comparable.
