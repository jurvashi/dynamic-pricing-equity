# One command reproduces everything from the raw files:  make all
# Dev run on the 200-household sample (writes to */dev/):  DEV=1 make clean events eda
# Note: `clean` is the data-cleaning STAGE (study plan 5.2), not a target that deletes outputs.

PY := .venv/bin/python
export DEV

.PHONY: all test ingest clean events eda

all: test ingest clean events eda

test:
	$(PY) -m pytest

ingest:
	$(PY) -m src.ingest

clean:
	$(PY) -m src.clean

events:
	$(PY) -m src.events

eda:
	$(PY) -m src.eda
