# SpeedVitals

**URL**: https://speedvitals.com/  
**Best for**: Combined lab tests, multi-location TTFB, and real-user monitoring in one place  
**Cost**: Generous free plan; paid from ~$19/month

## How to Use

1. Create a free account or use the public test interface.
2. Enter a URL and run a lab test (multiple locations available even on free).
3. Review waterfalls, Core Web Vitals, and TTFB from many regions.
4. Optionally enable RUM (real-user monitoring) for ongoing field data.

## Key Metrics Provided

- Lab Lighthouse-style scores and waterfalls from multiple locations
- TTFB tests from ~30 locations
- Real-user monitoring (RUM) metrics when enabled
- Historical trends and monitoring alerts on paid plans
- CDN detection and other modern diagnostics

## Real-World Example

**Scenario**: Need both a quick multi-region TTFB check and ongoing monitoring without jumping between tools.

1. Run SpeedVitals lab + TTFB suite on the critical checkout page.
2. Identify that one European PoP has elevated TTFB.
3. Enable RUM for the production origin.
4. After a week, RUM confirms the same regional pattern for real users.
5. Engineering adjusts CDN routing; subsequent tests and RUM show recovery.

**Support tip**: Excellent middle ground between pure free tools and full enterprise monitoring platforms.
