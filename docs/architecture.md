# Architecture (High Level)

**Input:** JSONL security events in `data/`  
**Processing:** `src/parse_logs.py` parses and normalizes timestamps to UTC  
**Analysis:** `src/detections.py` applies YAML rules in `detections/rules.yml`  
**Output:** `src/report_builder.py` produces a Markdown incident report

## Data flow
1) Parse JSONL → `Event` objects  
2) Build timeline → `timeline.json`  
3) Run detections → `alerts.json`  
4) Build report → `report.md`
