# One command reproduces everything from the raw files:  make all   (re-fits the event study, RUN_EVENT_STUDY=1)
# Report only, loading the saved event-study fit (~20 min faster):  make report   (RUN_EVENT_STUDY=1 make report re-fits it)
# Dev run on the 200-household sample (writes to */dev/):  DEV=1 make clean events eda
# Demonstration run on the bundled 50-household sample in data/sample/ (writes to */sample/):  make sample
#   Sample results are for demonstration only; they are NOT the study's findings.
# Note: `clean` is the data-cleaning STAGE (study plan 5.2), not a target that deletes outputs.

PY := .venv/bin/python
# Preprocessing and EDA are helper notebooks; all analysis code is in report.ipynb. Notebooks are executed in place (full data) or into
# outputs/notebooks/dev/ (DEV=1) / outputs/notebooks/sample/ (SAMPLE=1), so the committed
# notebooks always show full-data results.
NB_RUN = .venv/bin/jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=-1 \
	$(if $(filter 1,$(SAMPLE)),--output-dir outputs/notebooks/sample,$(if $(filter 1,$(DEV)),--output-dir outputs/notebooks/dev,--inplace))
export DEV SAMPLE RUN_EVENT_STUDY

# preprocessing = notebooks/00_preprocessing.ipynb, which runs and documents ingest, clean, events, placebo, events_w3
STAGES := preprocessing eda report

.PHONY: all sample sample_data preprocessing report pdf abstract test ingest clean events placebo eda events_w3

all: RUN_EVENT_STUDY = 1
all: test $(STAGES) abstract

# Whole pipeline on data/sample/ (50 households, 2013). Every output goes to a sample/ subfolder.
sample:
	@date +%s > outputs/.sample_start
	$(MAKE) SAMPLE=1 test $(STAGES)
	@echo "make sample: finished in $$(( $$(date +%s) - $$(cat outputs/.sample_start) )) s. Demonstration only; not the study's findings."

# PDFs of the report and every notebook, with their committed outputs (HTML via nbconvert, then headless Chrome).
CHROME ?= /Applications/Google Chrome.app/Contents/MacOS/Google Chrome
# Links to repository files must point to GitHub: printed as they are, Chrome would turn them into local file:// paths.
REPO_URL := https://github.com/jurvashi/dynamic-pricing-equity/blob/main/
NOTEBOOKS := report.ipynb $(sort $(wildcard notebooks/*.ipynb))
pdf:
	mkdir -p pdf/html
	for nb in $(NOTEBOOKS); do \
		name=$$(basename $$nb .ipynb); \
		.venv/bin/jupyter nbconvert --to html --output-dir pdf/html --output $$name \
			--TagRemovePreprocessor.enabled=True --TagRemovePreprocessor.remove_cell_tags='{"hide-appendix"}' $$nb && \
		sed -E -i.bak -e 's#</head>#<style>pre, code, .jp-OutputArea-output pre { white-space: pre-wrap !important; overflow-wrap: anywhere; } .jp-RenderedHTMLCommon table { font-size: 85%; }</style></head>#' \
			-e 's#href="(README.md|notebooks/|pdf/)#href="$(REPO_URL)\1#g' pdf/html/$$name.html && \
		"$(CHROME)" --headless=new --disable-gpu --no-pdf-header-footer --run-all-compositor-stages-before-draw \
			--virtual-time-budget=20000 --print-to-pdf="$(CURDIR)/pdf/$$name.pdf" "file://$(CURDIR)/pdf/html/$$name.html" || exit 1; \
	done

# Graphical abstract for the README, drawn from the full-data tables in outputs/tables/ (not run by `make sample`).
abstract:
	$(PY) graphical_abstract.py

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

events_w3:
	$(PY) -m src.events --window-hours 3
