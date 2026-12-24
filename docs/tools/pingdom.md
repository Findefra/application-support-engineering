# Pingdom Website Speed Test

**URL**: https://tools.pingdom.com/  
**Best for**: Quick, simple load-time grade and basic waterfall; pairs well with Pingdom uptime monitoring  
**Cost**: Free one-off tests; paid monitoring plans

## How to Use

1. Go to https://tools.pingdom.com/
2. Enter the URL and choose a test location.
3. Run the test.
4. Review the performance grade, load time, page size, requests, and the waterfall.

For ongoing checks, use a paid Pingdom account to schedule tests and receive alerts.

## Key Metrics Provided

- Overall Performance Grade (A–F style)
- Load Time
- Page Size and Number of Requests
- Waterfall of individual resources
- Content breakdown by type (HTML, CSS, JS, images, etc.)
- Basic timing phases

Note: Free tests typically run without heavy network throttling, so scores can look better than real mobile users experience.

## Real-World Example

**Scenario**: Support needs a fast, shareable report for a non-technical stakeholder who asked “how slow is the homepage?”

1. Run Pingdom from a relevant location (e.g., New York or London).
2. Report shows Grade B, 2.8 s load time, 1.4 MB page, 87 requests.
3. Waterfall highlights two large unoptimized images and a slow third-party font.
4. **Action**: Compress images and self-host or subset the font.
5. Share the public report link in the ticket; stakeholders can see the before/after after the fix.

**Support tip**: Pair a free Pingdom snapshot with PageSpeed Insights field data for a more complete picture.
