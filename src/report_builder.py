import json
from typing import Any, Dict, List

from .detections import Alert


def build_report_md(timeline: List[Dict[str, Any]], alerts: List[Alert]) -> str:
    lines: List[str] = []
    lines.append("# Threat Analysis Report\n")
    lines.append("## Executive Summary\n")
    lines.append("- **Overview:** Suspicious activity detected in authentication and web layers.\n")
    lines.append("- **Impact (estimated):** Unauthorized access attempt and probable SQL injection probing.\n")
    lines.append("- **Recommended Actions:** Block offending IPs, enforce MFA, review DB query parameterization.\n")

    lines.append("\n## Alerts\n")
    if not alerts:
        lines.append("_No alerts triggered._\n")
    else:
        for a in sorted(alerts, key=lambda x: str(x.severity), reverse=True):
            lines.append(f"### {a.rule_id} | {a.title}\n")
            lines.append(f"- **Severity:** {a.severity}\n")
            lines.append(f"- **First Seen:** {a.first_seen}\n")
            lines.append(f"- **Last Seen:** {a.last_seen}\n")
            lines.append(f"- **Count:** {a.count}\n")
            if a.group:
                lines.append(f"- **Group:** `{json.dumps(a.group, ensure_ascii=False)}`\n")
            lines.append("\n**Evidence (last events):**\n")
            lines.append("```json\n" + json.dumps(a.evidence, ensure_ascii=False, indent=2) + "\n```\n")

    lines.append("\n## Timeline\n")
    lines.append("```json\n" + json.dumps(timeline, ensure_ascii=False, indent=2) + "\n```\n")

    lines.append("\n## Mitigations\n")
    lines.append("- Add MFA for privileged accounts.\n")
    lines.append("- Apply rate-limiting + IP reputation blocking on `/login`.\n")
    lines.append("- Ensure parameterized queries and input validation.\n")
    lines.append("- Turn detections into SIEM rules and monitor continuously.\n")

    return "\n".join(lines)
