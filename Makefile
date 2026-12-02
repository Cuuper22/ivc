# Active Key #1-#8 Indus Script Decipherment Pipeline
#
# Quick reviewer audit (~2 minutes, offline):
#   python3 -m pip install -r requirements.txt
#   make check && make verify
#
# Full deliverables + interactive site + figures:
#   make reproduce
#   make site
#   make figures
#   make pdf

PYTHON   ?= python3
NODE     ?= node
BUILD    ?= build
LEGACY   := archive/early_attempts

.PHONY: all check verify reproduce site figures pdf legacy-audit legacy-db clean

all: check verify

define CHECK_PY
import ast, pathlib, sys
skip = {"archive", "evidence", "build", "node_modules", ".git"}
files = [p for p in pathlib.Path(".").rglob("*.py") if not skip & set(p.parts)]
bad = 0
for p in files:
    try:
        ast.parse(p.read_bytes(), str(p))
    except SyntaxError as e:
        print("SYNTAX ERROR", p, e)
        bad += 1
print("active python files parsed:", len(files), "errors:", bad)
sys.exit(1 if bad else 0)
endef
export CHECK_PY

# Syntax-check every active Python script and every interactive site JS bundle.
check:
	@$(PYTHON) -c "$$CHECK_PY"
	@for f in docs/*.js; do $(NODE) --check $$f || exit 1; done; echo "node --check ok: $$(ls docs/*.js | wc -l) files"

# Run the 60-check Key #8 End-to-End Verification Suite (Tiers 1-3: contracts, numerics, cross-doc sync).
verify:
	$(PYTHON) work_scripts/verify_key8_e2e.py --tier 1
	$(PYTHON) work_scripts/verify_key8_e2e.py --tier 2
	$(PYTHON) work_scripts/verify_key8_e2e.py --tier 3

# Verify every Key #1-#8 deliverable and master audit ledger (add --live to rerun 5,000-shuffle meta-analysis).
reproduce:
	$(PYTHON) work_scripts/reproduce_all_keys.py --skip-live --verify-deliverables

# Rebuild the 129-node Proof DAG Explorer and flagship GitHub Pages visual site in docs/.
site:
	$(PYTHON) work_scripts/build_map_page.py
	$(PYTHON) work_scripts/build_docs_site.py

# Regenerate publication figures paper/figures/fig1..5.{png,pdf,svg}.
figures:
	$(PYTHON) work_scripts/generate_key8_figures.py

# Recompile the 20-page manuscript PDF (requires xelatex & bibtex).
pdf:
	$(MAKE) -C paper

# Legacy Sept 2026 Mahadevan constraint audit (preserved in archive/early_attempts/).
legacy-audit:
	$(PYTHON) $(LEGACY)/research/tools/mahadevan_constraint_audit.py \
	  --input $(LEGACY)/research/data/mahadevan_20260905/concordance_documents.json.gz \
	  --output $(BUILD)/audit

# Legacy Sept 2026 SQLite database build (preserved in archive/early_attempts/).
legacy-db:
	$(NODE) --no-warnings $(LEGACY)/db/build_db.mjs --db $(BUILD)/ivc.sqlite

clean:
	rm -rf $(BUILD)
