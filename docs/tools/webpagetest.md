# WebPageTest

**URL**: https://www.webpagetest.org/  
**Best for**: Deep forensic analysis, filmstrips, custom networks, multi-step journeys, global locations  
**Cost**: Free tier (~150 runs/month); paid plans for higher volume and private instances

## How to Use

1. Go to https://www.webpagetest.org/
2. Enter the URL.
3. Select Test Location, Browser, Connection (Cable, 4G, 3G, custom), Number of Runs, and advanced options (scripting, auth, etc.).
4. Start the test.
5. Review the waterfall, filmstrip, request details, domains breakdown, main-thread activity, and comparison views.

Supports scripting for multi-step flows (login → cart → checkout).

## Key Metrics Provided

- First View / Repeat View timings
- LCP, FCP, TTFB, Speed Index, Visual Complete, Fully Loaded
- Filmstrip of every frame of the load
- Full request waterfall with connection view (DNS, TCP, SSL, TTFB, download)
- Domain and content-type breakdowns
- Main-thread long tasks and JavaScript execution
- CPU utilization, processing breakdown
- Custom metrics via scripting

## Real-World Example

**Scenario**: Checkout page is intermittently slow only for users in Europe.

1. Run WebPageTest from a European location (e.g., London or Frankfurt) on both First and Repeat View, mobile 4G profile.
2. Filmstrip shows the LCP image (product photo) appears late; waterfall reveals the image is served from a US-only origin with no CDN edge in Europe and has a long TTFB.
3. Additional long task from a third-party payment script that is not cached.
4. **Action**: Enable CDN caching for product images in EU regions; move payment script to a CDN or defer non-critical parts.
5. Re-test from the same location: LCP drops from 4.1 s to 1.8 s; visual complete improves dramatically.

**Support tip**: Always run at least 3 runs and look at the median. Capture the test ID/URL so engineering can re-examine the exact waterfalls.
