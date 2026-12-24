# Automated Status Updates

**Document Type:** Implementation Guide + Runbook  
**Audience:** Application Support, SRE, Platform Engineering  
**Purpose:** Automate customer-facing status page updates from monitoring alerts and incident workflows  
**Companion docs:**
- [Customer-Facing Status Communication Templates](customer-facing-status-communication-templates.md)
- [Application Performance Monitoring Runbook](application-performance-monitoring-runbook.md)

**Last Updated:** 2026-12-23

---

## 1. Goals

- Reduce time-to-first-public-update during SEV-1/SEV-2 incidents
- Keep status page language consistent with approved templates
- Support both **fully automated** (guard-railed) and **human-approved** flows
- Work with common enterprise status page platforms (Atlassian Statuspage primary; extensible to others)

---

## 2. Architecture Overview

```
┌─────────────────────┐     ┌──────────────────────┐     ┌─────────────────────┐
│ Synthetic / APM /   │     │ Alertmanager /       │     │ Status Update       │
│ RUM / Customer      │────▶│ Grafana OnCall /     │────▶│ Service (script or  │
│ reports             │     │ PagerDuty / Webhook  │     │ GitHub Action)      │
└─────────────────────┘     └──────────────────────┘     └──────────┬──────────┘
                                                                   │
                                                                   ▼
                                                         ┌─────────────────────┐
                                                         │ Statuspage /        │
                                                         │ Better Stack / etc. │
                                                         └─────────────────────┘
```

**Recommended control model**

| Severity | Automation level | Rationale |
|----------|------------------|-----------|
| SEV-1 (multi-region critical journey down) | Auto-create “Investigating” + page humans | Speed matters; low false-positive risk if multi-region confirmed |
| SEV-2 | Auto-draft or auto-create with human ack within N minutes | Balance speed and accuracy |
| SEV-3 / SEV-4 | Manual or draft only | Avoid noise on public status page |

---

## 3. Status Mapping

| Internal phase | Statuspage `status` | Template to use |
|----------------|---------------------|-----------------|
| New / first detection | `investigating` | Investigating |
| Root cause known | `identified` | Identified / Working on a Fix |
| Fix deployed | `monitoring` | Monitoring |
| Recovered | `resolved` | Resolved |

Component impact (Statuspage):

| Internal signal | Component status |
|-----------------|------------------|
| Full outage | `major_outage` |
| Significant degradation | `partial_outage` or `degraded_performance` |
| Minor / single region | `degraded_performance` |
| Healthy | `operational` |

---

## 4. Guardrails (Required)

Before any automated public update:

1. **Multi-region or consecutive failure confirmation** for SEV-1 auto-create
2. **Allow-list of components** that automation is permitted to touch
3. **Rate limit** (e.g., max 1 new incident per component per 15–30 minutes)
4. **Maintenance window awareness** (suppress or mark as maintenance)
5. **Human override** always available (manual update wins)
6. **Audit log** of every automated action (who/what/when/payload)

---

## 5. Implementation Options

### Option A — Script + Webhook (recommended starting point)

1. Monitoring system sends webhook on confirmed alert
2. Lightweight service (Python script, AWS Lambda, Cloud Function, or GitHub Action) validates and maps the alert
3. Service calls Statuspage API to create or update the incident using the approved template text

See:
- [`scripts/statuspage/update_status.py`](../../scripts/statuspage/update_status.py)
- [`scripts/statuspage/README.md`](../../scripts/statuspage/README.md)

### Option B — Grafana OnCall / Alertmanager → Outgoing Webhook

- On alert fire: outgoing webhook calls your status-update endpoint or directly hits Statuspage (with caution)
- On resolve: second webhook transitions incident to `monitoring` or `resolved` after confirmation window

### Option C — GitHub Actions (manual or semi-auto)

- Support engineer runs a workflow with inputs: `action`, `component`, `message`, `status`
- Useful for controlled updates and auditability without giving every engineer API keys locally

Example workflow: [`.github/workflows/status-page-update.yml`](../../.github/workflows/status-page-update.yml)

### Option D — Native platform automation

- **Better Stack**: enable “Automatically create status page updates for new incidents”
- **incident.io**: Status Page API for create/update
- Prefer these when the monitoring and status page are already the same vendor

---

## 6. Message Construction Rules

Automation should **only** use pre-approved template skeletons and fill a small set of safe variables:

- Product / journey name (from allow-list)
- Region list (from alert labels)
- Next-update minutes (fixed or calculated)
- UTC timestamps

**Never** auto-publish:
- Speculative root cause
- Internal ticket IDs, hostnames, or employee names
- Raw error messages or stack traces

Example filled Investigating message:

```
We are currently investigating reports of slower than normal performance affecting Checkout.

Some customers may experience delays or difficulty completing actions.

Our team is actively working to identify the cause. We will provide an update within 30 minutes.

Posted: 2026-12-23 21:30 UTC | Next update by: 2026-12-23 22:00 UTC
```

---

## 7. End-to-End Flow (SEV-1 Example)

1. Synthetic checkout check fails in ≥2 regions for N consecutive runs
2. Alertmanager / Grafana fires SEV-1 with labels: `journey=checkout`, `regions=us-east,eu-west`, `severity=1`
3. Status update service:
   - Validates labels and confirmation rules
   - Creates Statuspage incident (`investigating`) with template body
   - Sets component(s) to `partial_outage` or `degraded_performance`
   - Posts internal Slack/Teams note with incident ID + status page link
4. On-call acknowledges and continues diagnosis
5. When root cause known → human or semi-auto update to `identified`
6. After fix → `monitoring`
7. After sustained healthy synthetics + RUM → `resolved` and components back to `operational`

---

## 8. Secrets & Configuration

Store in your secret manager / CI secrets (never in git):

| Variable | Description |
|----------|-------------|
| `STATUSPAGE_API_KEY` | Atlassian Statuspage API key |
| `STATUSPAGE_PAGE_ID` | Page ID |
| `STATUSPAGE_COMPONENT_MAP` | JSON map of journey → component ID (optional) |
| `STATUS_UPDATE_WEBHOOK_SECRET` | Shared secret to authenticate inbound webhooks |

---

## 9. Testing Checklist

- [ ] Dry-run mode creates no public incident (logs only)
- [ ] Valid SEV-1 payload creates Investigating incident with correct component
- [ ] Duplicate alert within rate-limit window does not create a second incident
- [ ] Resolve path moves incident to resolved and restores component
- [ ] Maintenance window suppresses public create
- [ ] Message contains no internal jargon or secrets
- [ ] Audit log entry written for every action

---

## 10. Related Scripts & Workflows

| Path | Purpose |
|------|---------|
| `scripts/statuspage/update_status.py` | Create / update / resolve Statuspage incidents |
| `scripts/statuspage/templates.json` | Approved message templates |
| `scripts/statuspage/README.md` | Usage and configuration |
| `.github/workflows/status-page-update.yml` | Manual / semi-automated GitHub Action |

---

## 11. Revision History

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | 2026-12-23 | Initial automated status updates guide |
