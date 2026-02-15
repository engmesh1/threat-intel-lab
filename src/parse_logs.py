import json
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any, Dict, List


@dataclass(frozen=True)
class Event:
    ts: datetime
    source: str
    host: str
    event_type: str
    raw: Dict[str, Any]


def _parse_ts(ts: str) -> datetime:
    if ts.endswith("Z"):
        ts = ts[:-1] + "+00:00"
    return datetime.fromisoformat(ts).astimezone(timezone.utc)


def read_jsonl(path: str) -> List[Event]:
    events: List[Event] = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            obj = json.loads(line)
            events.append(
                Event(
                    ts=_parse_ts(obj["ts"]),
                    source=obj.get("source", "unknown"),
                    host=obj.get("host", "unknown"),
                    event_type=obj.get("event_type", "unknown"),
                    raw=obj,
                )
            )
    events.sort(key=lambda e: e.ts)
    return events
