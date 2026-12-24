# Statuspage Automation Scripts

Automate or semi-automate customer-facing incident updates on **Atlassian Statuspage** using approved message templates.

## Prerequisites

- Python 3.9+
- Atlassian Statuspage API key
- Page ID (from Statuspage → API → Page ID)
- Optional: Component ID for the service/journey you are updating

## Configuration

```bash
export STATUSPAGE_API_KEY="your-api-key"
export STATUSPAGE_PAGE_ID="your-page-id"
export STATUSPAGE_COMPONENT_ID="optional-default-component-id"
```

## Commands

### Dry-run (safe – no public change)

```bash
python update_status.py create \
  --product "Checkout" \
  --status investigating \
  --impact major \
  --dry-run
```

### Create Investigating incident

```bash
python update_status.py create \
  --product "Checkout" \
  --status investigating \
  --component-status partial_outage \
  --impact major
```

### Update to Identified / Monitoring

```bash
python update_status.py update \
  --incident-id "<incident_id>" \
  --product "Checkout" \
  --status identified \
  --impact-summary "Increased latency on payment confirmation"
```

```bash
python update_status.py update \
  --incident-id "<incident_id>" \
  --product "Checkout" \
  --status monitoring
```

### Resolve

```bash
python update_status.py resolve \
  --incident-id "<incident_id>" \
  --product "Checkout" \
  --started-at "2026-12-23 21:05"
```

## Templates

Messages are loaded from `templates.json` and match the customer-facing communication templates in the runbooks. Only a small set of safe variables is substituted (`product`, times, impact summary).

## Webhook integration pattern

1. Configure your alertmanager / Grafana OnCall / synthetic platform to POST a JSON payload to an internal endpoint when a **confirmed** SEV-1/SEV-2 fires.
2. The endpoint validates shared secret + multi-region confirmation labels.
3. The endpoint invokes this script (or imports its functions) with `--status investigating`.
4. On sustained recovery, invoke `resolve`.

Example minimal payload your webhook might accept:

```json
{
  "action": "create",
  "product": "Checkout",
  "status": "investigating",
  "severity": 1,
  "regions": ["us-east", "eu-west"],
  "component_id": "abc123"
}
```

## Safety

- Prefer `--dry-run` while testing.
- Restrict API key scope and rotate regularly.
- Do not put API keys in the repository.
- Keep public messages free of internal jargon and infrastructure details.

See also: [Automated Status Updates runbook](../../docs/runbooks/automated-status-updates.md)
