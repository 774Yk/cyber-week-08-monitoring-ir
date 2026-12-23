"""Offline detection and incident timeline engine for synthetic events.

Author: Y_774 | Telegram: @Y_774 | Instagram: @Y.77.4 | GitHub: 774Yk
Contact: yassenalhajere@gmail.com
"""
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path
import json
import re

@dataclass(frozen=True)
class Alert:
    rule_id: str
    severity: str
    timestamp: str
    actor: str
    message: str
    event_index: int


def parse_events(path: Path) -> list[dict]:
    events = []
    for line_number, line in enumerate(path.read_text().splitlines(), 1):
        if not line.strip():
            continue
        try:
            event = json.loads(line)
        except json.JSONDecodeError as exc:
            raise ValueError(f"invalid JSON event on line {line_number}") from exc
        required = {"timestamp", "event", "actor", "source"}
        if not required.issubset(event):
            raise ValueError(f"event on line {line_number} is missing required fields")
        events.append(event)
    return events


def detect(events: list[dict]) -> list[Alert]:
    alerts = []
    failed_by_actor: dict[str, int] = {}
    for index, event in enumerate(events):
        actor = str(event["actor"])
        name = str(event["event"])
        timestamp = str(event["timestamp"])
        if name == "login_failure":
            failed_by_actor[actor] = failed_by_actor.get(actor, 0) + 1
            if failed_by_actor[actor] >= 3:
                alerts.append(Alert("IR-001", "high", timestamp, actor, "three or more login failures in the event window", index))
        if name == "privilege_change" and event.get("new_role") == "admin":
            alerts.append(Alert("IR-002", "high", timestamp, actor, "account received an admin role", index))
        if name == "data_export" and int(event.get("records", 0)) >= 100:
            alerts.append(Alert("IR-003", "medium", timestamp, actor, "large simulated data export", index))
        if name == "malware_alert":
            alerts.append(Alert("IR-004", "critical", timestamp, actor, "synthetic endpoint malware alert", index))
    return alerts


def timeline(events: list[dict], alerts: list[Alert]) -> dict:
    return {"scope": "synthetic local events", "event_count": len(events), "alert_count": len(alerts), "alerts": [asdict(a) for a in alerts], "events": events}


def analyze(path: Path) -> dict:
    events = parse_events(path)
    return timeline(events, detect(events))
