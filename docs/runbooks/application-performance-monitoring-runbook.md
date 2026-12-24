# Application Performance Monitoring & Application Support Runbook

**Document Type:** Operational Runbook  
**Audience:** Application Support, SRE, Platform Engineering, On-Call  
**Scope:** Enterprise applications (web, APIs, critical user journeys)  
**Last Updated:** 2026-12-23  
**Owner:** Application Support / SRE  

---

## 1. Purpose

This runbook defines standard operating procedures for:

- Continuous application performance monitoring
- Detection, triage, and resolution of performance-related incidents
- Escalation and communication during degradations
- Post-incident activities and continuous improvement

It is designed for enterprise environments where availability, latency, and user experience directly impact revenue, compliance, and customer trust.

---

## 2. Scope & Applicability

**In Scope**
- Public-facing and internal web applications
- Critical APIs and backend services supporting user journeys
- Core Web Vitals and key transaction performance (login, search, checkout, etc.)
- Synthetic monitoring, Real User Monitoring (RUM), APM, and infrastructure correlation

**Out of Scope**
- Pure infrastructure failures with no application impact (handled by Infrastructure runbooks)
- Security incidents (handled by Security Incident Response)
- Non-production environments (except when used for validation)

---

## 3. Roles & Responsibilities

| Role | Responsibilities |
|------|------------------|
| **Application Support L1** | Initial alert triage, basic diagnostics, ticket creation, customer communication |
| **Application Support L2 / SRE** | Deep diagnostics, performance analysis, mitigation, escalation |
| **Platform / Cloud Engineering** | Infrastructure, CDN, networking, capacity changes |
| **Development Teams** | Code-level fixes, releases, performance optimizations |
| **On-Call Engineer** | Owns incident until resolution or formal handoff |
| **Incident Commander** (Major incidents) | Coordination, communication, decision authority |

---

## 4. Monitoring Stack (Standard Enterprise)

### 4.1 Layers

1. **Synthetic Monitoring** – Proactive checks of critical journeys and APIs (multi-region)
2. **Real User Monitoring (RUM)** – Field data (Core Web Vitals, errors, geography/device)
3. **APM / Tracing** – Distributed traces, service latency, error rates, dependencies
4. **Infrastructure & Platform Metrics** – CPU, memory, network, database, cache, CDN
5. **Logs** – Application and access logs correlated with traces
6. **Lab / Diagnostic Tools** – WebPageTest, Lighthouse, GTmetrix, Yellow Lab Tools (on-demand)

### 4.2 Critical Signals

| Signal | Source | Typical Threshold Guidance |
|--------|--------|---------------------------|
| Journey success rate | Synthetic | < 99% over sustained period → investigate |
| LCP / INP / CLS | RUM (75th percentile) | Outside Google “Good” thresholds |
| API latency (p95/p99) | APM / Synthetic | Breach of service SLO |
| Error rate | APM / Logs | Sustained elevation above baseline |
| TTFB / Origin latency | Synthetic / CDN | Regional or global degradation |
| Dependency saturation | APM / Infra | Queue depth, connection pool, CPU |

---

## 5. Alert Severity & Response Targets

| Severity | Definition | Response Target | Example |
|----------|------------|-----------------|---------|
| **SEV-1** | Critical user journey fully broken or major revenue impact | Immediate (pages on-call) | Checkout completely failing in multiple regions |
| **SEV-2** | Significant degradation affecting many users | < 15–30 min | Login p95 > 5s or high error rate |
| **SEV-3** | Noticeable degradation, limited scope | < 2–4 hours | Single region latency increase, non-critical page |
| **SEV-4** | Minor / informational | Next business day | Slight trend change, single flaky check |

**Alert Hygiene Rules**
- Prefer consecutive failures + multi-region confirmation for SEV-1/2
- Suppress or quiet during approved maintenance windows
- Always include diagnostic links (synthetic run, trace, dashboard) in the alert payload

---

## 6. Standard Incident Response Workflow

### 6.1 Detection

Alerts may originate from:
- Synthetic monitoring (journey or API failure / latency)
- RUM threshold breaches
- APM error rate or latency anomalies
- Customer reports / support tickets
- Capacity or infrastructure alerts that correlate with application impact

### 6.2 Initial Triage (L1 / On-Call) – First 5–15 minutes

1. **Acknowledge** the alert and claim ownership.
2. **Confirm scope**:
   - Which journeys / endpoints / regions are affected?
   - Is it synthetic only, RUM, or both?
   - Any recent deployments, config changes, or third-party incidents?
3. **Check status pages** of critical dependencies (CDN, payment, identity, cloud provider).
4. **Open or update** an incident ticket with:
   - Start time
   - Affected services and user impact
   - Current severity
   - Links to dashboards, synthetic runs, and traces
5. **Communicate** initial status to stakeholders (Slack / status channel) if SEV-1 or SEV-2.

### 6.3 Diagnosis

**Quick path (most common)**

| Step | Action | Tools |
|------|--------|-------|
| 1 | Reproduce with synthetic or manual test from affected region | Synthetic platform, browser |
| 2 | Inspect waterfall / filmstrip / HAR | WebPageTest, GTmetrix, synthetic artifacts |
| 3 | Check Core Web Vitals and field data | RUM / PageSpeed Insights / CrUX |
| 4 | Examine distributed traces for the failing transaction | APM |
| 5 | Correlate with infrastructure & dependency health | Metrics, logs, CDN, DB |
| 6 | Identify change window (deploy, feature flag, config, third-party) | Change log, CI/CD, feature flags |

**Common root-cause categories**
- Recent application or configuration change
- Third-party script or tag regression
- CDN / DNS / TLS / regional routing issue
- Backend dependency saturation or timeout
- Resource exhaustion (CPU, memory, connections, cache miss storm)
- Client-side performance regression (large assets, main-thread blocking)

### 6.4 Mitigation

Apply the least-risky effective mitigation:

- Rollback recent deployment or feature flag
- Scale out / increase capacity
- Fail over or shift traffic (CDN, load balancer, region)
- Disable or defer problematic third-party script
- Enable degraded mode or circuit breaker
- Purge or warm cache if applicable

Document every mitigation action and its result.

### 6.5 Resolution & Verification

1. Confirm recovery via:
   - Synthetic checks (multiple regions)
   - RUM trend returning to baseline
   - APM error rate and latency normalized
2. Keep the incident open until sustained recovery is observed (typically 15–30+ minutes of healthy signals).
3. Update stakeholders and close or downgrade the incident.

---

## 7. Communication

### Internal (Team / Incident Channel)

**Initial SEV-1/2 Notification**
```
[INCIDENT] SEV-X – <Journey/Service> degradation
Impact: <user-facing description>
Regions: <list>
Started: <time UTC>
Status: Investigating
IC / Owner: <name>
Next update: <time>
```

**Update**
```
[UPDATE] <Incident ID>
Current status: <Investigating / Mitigating / Monitoring>
Actions taken: <brief>
ETA / Next update: <time>
```

**Resolution**
```
[RESOLVED] <Incident ID>
Root cause (preliminary): <one line>
Resolution: <action>
Duration: <start–end>
Follow-up: Post-incident review scheduled
```

### Customer-Facing (Public)

For status page posts, customer emails, in-app banners, social updates, and support replies, use the dedicated template set:

**→ [Customer-Facing Status Communication Templates](customer-facing-status-communication-templates.md)**

That document includes ready-to-use templates for Investigating, Identified, Monitoring, Resolved, Regional Impact, Degraded Performance, Maintenance, Third-Party issues, and individual support replies.

---

## 8. Escalation Path

| Condition | Escalate To |
|-----------|-------------|
| Cannot identify cause within triage window | L2 / SRE / Platform |
| Requires code change or rollback authority | Development team + Release manager |
| Infrastructure or network layer | Cloud / Network / Platform Engineering |
| Third-party vendor issue | Vendor support + internal owner |
| Major customer or executive impact | Incident Commander + Management |

Always escalate with context: timeline, impact, actions already taken, and current hypothesis.

---

## 9. Post-Incident Activities

Within 48–72 hours of SEV-1/2 resolution:

1. **Blameless post-incident review**
2. Document:
   - Timeline
   - Detection method (synthetic, RUM, customer, etc.)
   - Root cause and contributing factors
   - What went well / what needs improvement
   - Action items with owners and due dates
3. Update this runbook, synthetic checks, alert thresholds, or dashboards as needed
4. Track action items to closure

---

## 10. Standard Operating Cadence (Non-Incident)

| Cadence | Activity |
|---------|----------|
| Continuous | Synthetic checks, RUM, APM, alerting |
| Daily | Review overnight alerts and flaky checks |
| Weekly | Performance trend review, flaky synthetic cleanup, capacity signals |
| Bi-weekly / Sprint | Review new releases for performance impact |
| Monthly | SLO / error budget review, runbook and tooling updates |
| Quarterly | Architecture and dependency risk review |

---

## 11. Performance Diagnostic Checklist (Quick Reference)

When performance is degraded:

- [ ] Confirm which regions and journeys are affected
- [ ] Compare synthetic vs RUM data
- [ ] Check recent deployments, flags, and config changes
- [ ] Inspect waterfall for slow or failing resources
- [ ] Review Core Web Vitals (LCP, INP, CLS)
- [ ] Examine APM traces for the critical path
- [ ] Check dependency health (DB, cache, third parties, CDN)
- [ ] Review infrastructure saturation metrics
- [ ] Validate TLS, DNS, and routing if regional
- [ ] Capture evidence (screenshots, HAR, trace IDs, logs)

---

## 12. Related Documents & Tools

- [Customer-Facing Status Communication Templates](customer-facing-status-communication-templates.md)
- [Synthetic Monitoring Strategy](../synthetic-monitoring/strategy.md)
- [Synthetic Monitoring Checklist](../synthetic-monitoring/checklist.md)
- [E-commerce Checkout Monitoring](../synthetic-monitoring/ecommerce-checkout.md)
- [Multi-Region Strategies](../synthetic-monitoring/multi-region.md)
- [CI/CD Integration](../synthetic-monitoring/cicd-integration.md)
- [Metrics Glossary](../metrics.md)
- Performance testing tools under `docs/tools/`

---

## 13. Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-23 | Application Support Engineering | Initial enterprise runbook |
| 1.1 | 2026-12-23 | Application Support Engineering | Linked customer-facing status communication templates |

---

**Note:** Customize severity definitions, response targets, tooling names, and escalation contacts to match your organization’s actual stack and policies before production use.
