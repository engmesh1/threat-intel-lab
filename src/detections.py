from __future__ import annotations

from dataclasses import dataclass
from datetime import timedelta
from typing import Any, Dict, List, Tuple

import yaml

from .parse_logs import Event


@dataclass
class Alert:
    rule_id: str
    title: str
    severity: str
    group: Dict[str, Any]
    first_seen: str
    last_seen: str
    count: int
    evidence: List[Dict[str, Any]]


def _contains_any(value: str, needles: List[str]) -> bool:
    v = (value or "").lower()
    return any(n.lower() in v for n in needles)


def load_rules(path: str) -> Dict[str, Any]:
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


def run_detections(events: List[Event], rules_doc: Dict[str, Any]) -> List[Alert]:
    alerts: List[Alert] = []

    for r in rules_doc.get("rules", []):
        rid = r["id"]
        title = r["title"]
        severity = r.get("severity", "low")
        group_by = r.get("group_by", [])

        match_exact = r.get("match", {})
        match_contains = r.get("match_contains", {})

        threshold = r.get("threshold")
        count_needed = int(threshold["count"]) if threshold else 1
        window = int(threshold["window_seconds"]) if threshold else 0

        buckets: Dict[Tuple[Any, ...], List[Event]] = {}

        for e in events:
            ok = True
            for k, v in match_exact.items():
                if e.raw.get(k) != v:
                    ok = False
                    break
            if not ok:
                continue

            for k, needles in match_contains.items():
                if not _contains_any(str(e.raw.get(k, "")), needles):
                    ok = False
                    break
            if not ok:
                continue

            key = tuple(e.raw.get(k) for k in group_by) if group_by else ("__all__",)
            buckets.setdefault(key, []).append(e)

        for key, evs in buckets.items():
            evs.sort(key=lambda x: x.ts)

            if window > 0:
                i = 0
                for j in range(len(evs)):
                    while evs[j].ts - evs[i].ts > timedelta(seconds=window):
                        i += 1
                    window_events = evs[i : j + 1]
                    if len(window_events) >= count_needed:
                        group = {group_by[idx]: key[idx] for idx in range(len(group_by))}
                        evidence = [w.raw for w in window_events[-min(5, len(window_events)) :]]
                        alerts.append(
                            Alert(
                                rule_id=rid,
                                title=title,
                                severity=severity,
                                group=group,
                                first_seen=window_events[0].ts.isoformat(),
                                last_seen=window_events[-1].ts.isoformat(),
                                count=len(window_events),
                                evidence=evidence,
                            )
                        )
                        break
            else:
                if len(evs) >= count_needed:
                    group = {group_by[idx]: key[idx] for idx in range(len(group_by))}
                    evidence = [w.raw for w in evs[-min(5, len(evs)) :]]
                    alerts.append(
                        Alert(
                            rule_id=rid,
                            title=title,
                            severity=severity,
                            group=group,
                            first_seen=evs[0].ts.isoformat(),
                            last_seen=evs[-1].ts.isoformat(),
                            count=len(evs),
                            evidence=evidence,
                        )
                    )

    uniq: Dict[Tuple[str, Tuple[Tuple[str, Any], ...]], Alert] = {}
    for a in alerts:
        uniq[(a.rule_id, tuple(sorted(a.group.items())))] = a
    return list(uniq.values())
