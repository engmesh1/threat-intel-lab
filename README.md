# Threat Analysis Lab (Mini DFIR + Detections)

A lightweight lab that ingests **JSONL security events**, builds a clean **UTC timeline**, runs **rule-based detections (YAML)**, and generates a **portfolio-ready incident report**.

## What this repo delivers
- **Timeline generator** (UTC normalized)
- **Rule-based detections** (YAML rules, grouped + thresholded)
- **Report builder** that outputs a clean Markdown incident report
- **Sample dataset** you can replace with your own logs

## Repository Structure
```text
.
├── data/                # sample logs (JSONL)
├── detections/          # YAML detection rules
├── docs/                # short architecture notes
├── reports/             # report templates
├── sample_output/       # generated outputs (gitignored)
├── src/                 # parsers + timeline + detections + report builder
└── tests/               # minimal sanity tests
```

## Quick Start
### 1) Create venv + install deps
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 2) Run
```bash
python -m src.main
```

## Output
- `sample_output/timeline.json` → normalized event sequence
- `sample_output/alerts.json` → triggered detections with evidence
- `sample_output/report.md` → final report ready to share

## Detections Included
- Brute force on privileged user (threshold + time window)
- SQL injection patterns in web query strings
- Suspicious DB query patterns

## Extend it
- Add new rules in `detections/rules.yml`
- Swap the dataset in `data/` with your own events (keep JSONL format)
- Integrate with your SIEM project later (send alerts as webhook, write to DB, etc.)

## License
MIT
