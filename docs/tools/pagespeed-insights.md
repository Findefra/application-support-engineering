# Google PageSpeed Insights

**URL**: https://pagespeed.web.dev/  
**Best for**: Quick baseline of real-user Core Web Vitals + actionable lab recommendations  
**Cost**: Completely free

## How to Use

1. Go to https://pagespeed.web.dev/
2. Enter the full URL of the page (homepage, product, checkout, etc.).
3. Click **Analyze**.
4. Review both the **Field** (CrUX real-user) and **Lab** (Lighthouse) sections for mobile and desktop.
5. Expand the diagnostics and opportunities lists for prioritized fixes.

You can also use the PageSpeed Insights API for automated checks.

## Key Metrics Provided

### Field Data (Chrome User Experience Report – CrUX)
- LCP, INP, CLS at the 75th percentile over the trailing 28 days
- Origin-level fallback if the specific URL lacks sufficient samples
- Pass/Fail assessment against Core Web Vitals thresholds

### Lab Data (Lighthouse)
- Performance score (0–100)
- LCP, FCP, TBT, CLS, Speed Index
- Opportunities (e.g., “Serve images in next-gen formats”, “Eliminate render-blocking resources”)
- Diagnostics (main-thread work, network dependency tree, etc.)
- Accessibility, Best Practices, and SEO scores

## Real-World Example

**Scenario**: Customer reports “the product page feels slow on mobile.”

1. Run PSI on the product URL.
2. Field data shows LCP 3.8 s (Needs Improvement) and INP 280 ms (Poor).
3. Lab report highlights:
   - Largest Contentful Paint element is a 1.2 MB hero image served as PNG.
   - Several render-blocking CSS/JS files from a third-party review widget.
4. **Action for Support / Engineering**:
   - Convert hero image to WebP/AVIF and add proper `sizes`/`srcset`.
   - Defer or async the review widget script; load it after interaction or on scroll.
5. Re-test after deploy: Field data will take ~28 days to fully reflect, but lab LCP drops to ~1.9 s and TBT improves significantly.

**Tip for Support tickets**: Always capture both mobile and desktop results and note the date of the CrUX data window.
