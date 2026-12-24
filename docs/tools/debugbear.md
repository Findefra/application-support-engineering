# DebugBear

**URL**: https://www.debugbear.com/  
**Best for**: Continuous Core Web Vitals monitoring, regression alerts, and deep request analysis for engineering teams  
**Cost**: Trial available; paid plans (agency/enterprise oriented)

## How to Use

1. Sign up and add the sites/pages you want to monitor.
2. Configure synthetic lab tests (locations, devices) and/or RUM.
3. Set performance budgets and alerts (email/Slack).
4. On each deploy or scheduled run, review waterfalls, long tasks, and third-party impact.
5. Use the dashboards to track LCP/INP/CLS over time.

## Key Metrics Provided

- Lab + RUM + CrUX data
- Detailed waterfalls and request-level analysis
- Long-task and main-thread breakdowns
- Third-party script impact
- Performance budgets and automated regression detection
- Historical trends tied to deploys

## Real-World Example

**Scenario**: A marketing campaign adds a new tag manager container. Support starts seeing elevated INP complaints two days later.

1. DebugBear alert fires because INP budget was breached on key pages.
2. Waterfall and long-task view pinpoints a new third-party script introduced by the campaign.
3. Team disables or optimizes the tag; metrics recover within the next monitoring cycle.
4. Post-mortem includes the DebugBear screenshots and timeline in the ticket.

**Support tip**: Best used when you need proactive detection rather than only reacting to user reports.
