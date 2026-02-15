from typing import Any, Dict, List
from .parse_logs import Event


def build_timeline(events: List[Event]) -> List[Dict[str, Any]]:
    out: List[Dict[str, Any]] = []
    for e in events:
        item: Dict[str, Any] = {
            "ts": e.ts.isoformat(),
            "host": e.host,
            "source": e.source,
            "event_type": e.event_type,
        }
        for k in (
            "user",
            "ip",
            "path",
            "method",
            "status",
            "process",
            "parent",
            "query",
            "user_agent",
        ):
            if k in e.raw:
                item[k] = e.raw[k]
        out.append(item)
    return out
