#!/usr/bin/env python3
"""
Automated / semi-automated Atlassian Statuspage incident updates.

Usage examples:
  # Dry-run create
  python update_status.py create --product Checkout --status investigating --dry-run

  # Create real incident
  python update_status.py create --product Checkout --status investigating --impact major

  # Update existing incident
  python update_status.py update --incident-id <id> --status monitoring

  # Resolve
  python update_status.py resolve --incident-id <id> --product Checkout

Environment:
  STATUSPAGE_API_KEY   (required for non-dry-run)
  STATUSPAGE_PAGE_ID   (required for non-dry-run)
  STATUSPAGE_COMPONENT_ID  (optional default component)
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Dict, Optional

try:
    import urllib.request
    import urllib.error
except ImportError:
    print("urllib is required", file=sys.stderr)
    sys.exit(1)

API_BASE = "https://api.statuspage.io/v1"
TEMPLATES_PATH = Path(__file__).with_name("templates.json")


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


def fmt_ts(dt: datetime) -> str:
    return dt.strftime("%Y-%m-%d %H:%M")


def load_templates() -> Dict[str, str]:
    with TEMPLATES_PATH.open(encoding="utf-8") as f:
        return json.load(f)


def render_message(status: str, product: str, **kwargs: Any) -> str:
    templates = load_templates()
    if status not in templates:
        raise ValueError(f"Unknown status template: {status}")

    now = utc_now()
    next_minutes = int(kwargs.get("next_update_minutes", 30))
    next_at = now + timedelta(minutes=next_minutes)

    values = {
        "product": product,
        "impact_summary": kwargs.get("impact_summary", "Elevated errors or latency for some users"),
        "next_update_minutes": next_minutes,
        "posted_at": fmt_ts(now),
        "next_update_at": fmt_ts(next_at),
        "started_at": kwargs.get("started_at", fmt_ts(now)),
    }
    return templates[status].format(**values)


def api_request(
    method: str,
    path: str,
    api_key: str,
    payload: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    url = f"{API_BASE}{path}"
    data = None
    headers = {
        "Authorization": f"OAuth {api_key}",
        "Content-Type": "application/json",
    }
    if payload is not None:
        data = json.dumps(payload).encode("utf-8")

    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            body = resp.read().decode("utf-8")
            return json.loads(body) if body else {}
    except urllib.error.HTTPError as e:
        err_body = e.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"Statuspage API {e.code}: {err_body}") from e


def create_incident(
    page_id: str,
    api_key: str,
    name: str,
    status: str,
    body: str,
    component_id: Optional[str],
    component_status: str,
    impact_override: Optional[str],
    deliver_notifications: bool,
    dry_run: bool,
) -> Dict[str, Any]:
    incident: Dict[str, Any] = {
        "name": name,
        "status": status,
        "body": body,
        "deliver_notifications": deliver_notifications,
    }
    if impact_override:
        incident["impact_override"] = impact_override
    if component_id:
        incident["component_ids"] = [component_id]
        # Also set component status via components metadata when supported
        incident["components"] = {component_id: component_status}

    payload = {"incident": incident}

    if dry_run:
        print("[DRY-RUN] Would create incident:")
        print(json.dumps(payload, indent=2))
        return {"id": "dry-run", "dry_run": True, "payload": payload}

    return api_request("POST", f"/pages/{page_id}/incidents", api_key, payload)


def update_incident(
    page_id: str,
    api_key: str,
    incident_id: str,
    status: str,
    body: str,
    component_id: Optional[str],
    component_status: Optional[str],
    deliver_notifications: bool,
    dry_run: bool,
) -> Dict[str, Any]:
    incident: Dict[str, Any] = {
        "status": status,
        "body": body,
        "deliver_notifications": deliver_notifications,
    }
    if component_id and component_status:
        incident["components"] = {component_id: component_status}

    payload = {"incident": incident}

    if dry_run:
        print(f"[DRY-RUN] Would update incident {incident_id}:")
        print(json.dumps(payload, indent=2))
        return {"id": incident_id, "dry_run": True, "payload": payload}

    return api_request(
        "PATCH", f"/pages/{page_id}/incidents/{incident_id}", api_key, payload
    )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Statuspage incident automation")
    sub = parser.add_subparsers(dest="command", required=True)

    def add_common(p: argparse.ArgumentParser) -> None:
        p.add_argument("--product", required=True, help="Customer-facing product/journey name")
        p.add_argument(
            "--status",
            choices=["investigating", "identified", "monitoring", "resolved"],
            help="Incident status",
        )
        p.add_argument("--impact-summary", default="Elevated errors or latency for some users")
        p.add_argument("--next-update-minutes", type=int, default=30)
        p.add_argument("--component-id", default=os.getenv("STATUSPAGE_COMPONENT_ID"))
        p.add_argument(
            "--component-status",
            default="degraded_performance",
            choices=[
                "operational",
                "degraded_performance",
                "partial_outage",
                "major_outage",
                "under_maintenance",
            ],
        )
        p.add_argument(
            "--impact",
            dest="impact_override",
            choices=["none", "minor", "major", "critical"],
            default=None,
        )
        p.add_argument("--no-notify", action="store_true", help="Do not notify subscribers")
        p.add_argument("--dry-run", action="store_true")
        p.add_argument("--started-at", default=None, help="For resolved template")

    create_p = sub.add_parser("create", help="Create a new incident")
    add_common(create_p)
    create_p.set_defaults(status="investigating")

    update_p = sub.add_parser("update", help="Update an existing incident")
    add_common(update_p)
    update_p.add_argument("--incident-id", required=True)
    update_p.add_argument(
        "--status",
        required=True,
        choices=["investigating", "identified", "monitoring", "resolved"],
    )

    resolve_p = sub.add_parser("resolve", help="Resolve an incident")
    add_common(resolve_p)
    resolve_p.add_argument("--incident-id", required=True)
    resolve_p.set_defaults(status="resolved", component_status="operational")

    return parser.parse_args()


def main() -> int:
    args = parse_args()
    status = args.status
    product = args.product
    body = render_message(
        status,
        product,
        impact_summary=args.impact_summary,
        next_update_minutes=args.next_update_minutes,
        started_at=args.started_at or fmt_ts(utc_now()),
    )

    name = f"Performance issue – {product}"
    deliver = not args.no_notify

    api_key = os.getenv("STATUSPAGE_API_KEY", "")
    page_id = os.getenv("STATUSPAGE_PAGE_ID", "")

    if not args.dry_run and (not api_key or not page_id):
        print(
            "STATUSPAGE_API_KEY and STATUSPAGE_PAGE_ID are required unless --dry-run",
            file=sys.stderr,
        )
        return 2

    if args.command == "create":
        result = create_incident(
            page_id=page_id,
            api_key=api_key,
            name=name,
            status=status,
            body=body,
            component_id=args.component_id,
            component_status=args.component_status,
            impact_override=args.impact_override,
            deliver_notifications=deliver,
            dry_run=args.dry_run,
        )
    else:
        result = update_incident(
            page_id=page_id,
            api_key=api_key,
            incident_id=args.incident_id,
            status=status,
            body=body,
            component_id=args.component_id,
            component_status=args.component_status if status != "resolved" else "operational",
            deliver_notifications=deliver,
            dry_run=args.dry_run,
        )

    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
