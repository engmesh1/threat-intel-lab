import json
from pathlib import Path

from .parse_logs import read_jsonl
from .timeline import build_timeline
from .detections import load_rules, run_detections
from .report_builder import build_report_md


def main() -> None:
    events = read_jsonl("data/events.sample.jsonl")
    timeline = build_timeline(events)
    rules = load_rules("detections/rules.yml")
    alerts = run_detections(events, rules)

    out_dir = Path("sample_output")
    out_dir.mkdir(exist_ok=True)

    (out_dir / "timeline.json").write_text(json.dumps(timeline, ensure_ascii=False, indent=2), encoding="utf-8")
    (out_dir / "alerts.json").write_text(
        json.dumps([a.__dict__ for a in alerts], ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    report = build_report_md(timeline, alerts)
    (out_dir / "report.md").write_text(report, encoding="utf-8")

    print("✅ Generated outputs in sample_output/: timeline.json, alerts.json, report.md")


if __name__ == "__main__":
    main()
