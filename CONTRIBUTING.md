# Contributing

## Setup
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run checks
```bash
python -m pytest -q
python -m ruff check .
python -m ruff format .
```
