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

# preprocessing = notebooks/00_preprocessing.ipynb, which runs and documents ingest, clean, events, placebo, events_w3
STAGES := preprocessing eda rq1_did rq1_es baseline rq2_bills rq2_placebo robustness figures report

.PHONY: all sample sample_data preprocessing report pdf test ingest clean events placebo eda rq1_did rq1_es baseline rq2_bills rq2_placebo figures events_w3 robustness

all: test $(STAGES)

# Whole pipeline on data/sample/ (50 households, 2013). Every output goes to a sample/ subfolder.
sample:
	@date +%s > outputs/.sample_start
	$(MAKE) SAMPLE=1 test $(STAGES)
	@echo "make sample: finished in $$(( $$(date +%s) - $$(cat outputs/.sample_start) )) s. Demonstration only; not the study's findings."

# PDFs of the report and every notebook, with their committed outputs (HTML via nbconvert, then headless Chrome).
CHROME ?= /Applications/Google Chrome.app/Contents/MacOS/Google Chrome
NOTEBOOKS := report.ipynb $(sort $(wildcard notebooks/*.ipynb))
pdf:
	mkdir -p pdf/html
	for nb in $(NOTEBOOKS); do \
		name=$$(basename $$nb .ipynb); \
		.venv/bin/jupyter nbconvert --to html --output-dir pdf/html --output $$name $$nb && \
		sed -i.bak 's#</head>#<style>pre, code, .jp-OutputArea-output pre { white-space: pre-wrap !important; overflow-wrap: anywhere; } .jp-RenderedHTMLCommon table { font-size: 85%; }</style></head>#' pdf/html/$$name.html && \
		"$(CHROME)" --headless=new --disable-gpu --no-pdf-header-footer --run-all-compositor-stages-before-draw \
			--virtual-time-budget=20000 --print-to-pdf="$(CURDIR)/pdf/$$name.pdf" "file://$(CURDIR)/pdf/html/$$name.html" || exit 1; \
	done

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

report:
	$(NB_RUN) report.ipynb

preprocessing:
	$(NB_RUN) notebooks/00_preprocessing.ipynb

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
