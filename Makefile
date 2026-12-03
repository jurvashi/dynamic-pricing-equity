# One command reproduces everything from the raw files:  make all
# Dev run on the 200-household sample (writes to */dev/):  DEV=1 make clean events eda
# Note: `clean` is the data-cleaning STAGE (study plan 5.2), not a target that deletes outputs.

PY := .venv/bin/python
# Analysis stages are self-contained notebooks, executed in place (full data) or into
# outputs/notebooks/dev/ (DEV=1) so the committed notebooks always show full-data results.
NB_RUN = .venv/bin/jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=-1 \
	$(if $(filter 1,$(DEV)),--output-dir outputs/notebooks/dev,--inplace)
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
	$(NB_RUN) notebooks/01_eda.ipynb
