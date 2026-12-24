# Yellow Lab Tools

**URL**: https://yellowlab.tools/  
**Best for**: Front-end quality scoring – DOM complexity, CSS/JS issues, page weight, requests  
**Cost**: Completely free and open source (also available as Docker/CLI)

## How to Use

1. Go to https://yellowlab.tools/
2. Enter the URL.
3. Choose device simulation (Phone / Tablet / Desktop / HD Desktop).
4. Optionally add cookies or advanced settings.
5. Run the test and review the global score plus category grades (A–F).

Categories include Page weight, Requests, DOM complexity, CSS complexity, JavaScript, Web fonts, Server config, and more.

## Key Metrics Provided

- Global score (0–100)
- Per-category grades and detailed findings:
  - Number of DOM nodes / depth
  - CSS complexity and unused rules
  - JavaScript DOM interactions and long tasks
  - Number of HTTP requests and domains
  - Image and font weight
  - Server configuration issues (compression, caching headers, etc.)
- In-depth lists of exact problems so developers can fix them

## Real-World Example

**Scenario**: Two similar product listing templates – one is noticeably heavier and slower on mobile.

1. Run Yellow Lab Tools on both templates (same device profile).
2. The slow template scores 58 vs 82. DOM complexity is graded F because every product card includes a full hidden detail panel in the initial HTML (thousands of extra nodes).
3. CSS complexity is also high due to many unused rules from a shared stylesheet.
4. **Action**: Render detail panels on demand (lazy or on click); purge unused CSS for the listing page.
5. Re-test: Global score rises above 80; page weight and request count drop; users experience faster initial paint.

**Support tip**: Yellow Lab Tools is excellent when PageSpeed/GTmetrix say “main-thread work is high” but you need the concrete DOM/CSS/JS reasons.
