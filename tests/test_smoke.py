from src.parse_logs import read_jsonl
from src.detections import load_rules, run_detections
from src.timeline import build_timeline


def test_pipeline_runs():
    events = read_jsonl("data/events.sample.jsonl")
    assert len(events) > 0

    timeline = build_timeline(events)
    assert len(timeline) == len(events)

    rules = load_rules("detections/rules.yml")
    alerts = run_detections(events, rules)
    assert len(alerts) >= 1
