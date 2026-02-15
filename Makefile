.PHONY: venv install run test lint format clean

venv:
	python3 -m venv .venv

install:
	. .venv/bin/activate && pip install -r requirements.txt

run:
	. .venv/bin/activate && python -m src.main

test:
	. .venv/bin/activate && pytest -q

lint:
	. .venv/bin/activate && ruff check .

format:
	. .venv/bin/activate && ruff format .

clean:
	rm -rf .venv sample_output .pytest_cache .ruff_cache
