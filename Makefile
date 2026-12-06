# One command reproduces everything from the raw files:  make all
# Dev run on the 200-household sample (writes to */dev/):  DEV=1 make clean events eda
# Demonstration run on the bundled 50-household sample in data/sample/ (writes to */sample/):  make sample
#   Sample results are for demonstration only; they are NOT the study's findings.
# Note: `clean` is the data-cleaning STAGE (study plan 5.2), not a target that deletes outputs.

PY := .venv/bin/python
# Analysis stages are self-contained notebooks, executed in place (full data) or into
# outputs/notebooks/dev/ (DEV=1) / outputs/notebooks/sample/ (SAMPLE=1), so the committed
# notebooks always show full-data results.
NB_RUN = .venv/bin/jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=-1 \
	$(if $(filter 1,$(SAMPLE)),--output-dir outputs/notebooks/sample,$(if $(filter 1,$(DEV)),--output-dir outputs/notebooks/dev,--inplace))
export DEV SAMPLE

STAGES := ingest clean events placebo eda rq1_did rq1_es baseline rq2_bills rq2_placebo events_w3 robustness figures

.PHONY: all sample sample_data test ingest clean events placebo eda rq1_did rq1_es baseline rq2_bills rq2_placebo figures events_w3 robustness

all: test $(STAGES)

# Whole pipeline on data/sample/ (50 households, 2013). Every output goes to a sample/ subfolder.
sample:
	@date +%s > outputs/.sample_start
	$(MAKE) SAMPLE=1 test $(STAGES)
	@echo "make sample: finished in $$(( $$(date +%s) - $$(cat outputs/.sample_start) )) s. Demonstration only; not the study's findings."

# Build data/sample/ from the full raw files (run once; needs the full-data households table).
sample_data:
	$(PY) -m src.sample

test:
	$(PY) -m pytest

ingest:
	$(PY) -m src.ingest

clean:
	$(PY) -m src.clean

events:
	$(PY) -m src.events

placebo:
	$(PY) -m src.placebo

eda:
	$(NB_RUN) notebooks/01_eda.ipynb

rq1_did:
	$(NB_RUN) notebooks/02_rq1_did.ipynb

rq1_es:
	$(NB_RUN) notebooks/03_rq1_eventstudy.ipynb

baseline:
	$(NB_RUN) notebooks/04_baseline_model.ipynb

rq2_bills:
	$(NB_RUN) notebooks/05_rq2_bills.ipynb

rq2_placebo:
	$(NB_RUN) notebooks/05b_rq2_placebo_windows.ipynb

figures:
	$(NB_RUN) notebooks/07_figures.ipynb

events_w3:
	$(PY) -m src.events --window-hours 3

robustness:
	$(NB_RUN) notebooks/06_robustness.ipynb
