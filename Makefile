GRAPHARCH ?= grapharch
OUTPUT_ROOT ?= output/grapharch

PYTHON ?= python3

.PHONY: all check-claims check-stories docs-build
all: docs-build

# Runs the query of every story on its sample data. Needs scripts/requirements.txt.
check-stories:
	$(PYTHON) scripts/check_stories.py

# Checks that another organization can add a child to each of the five trees.
# Needs scripts/requirements.txt. EKG_ONTOLOGIES names a checkout of
# EKGF/ekg-ontologies; without it the ontologies are read from GitHub.
check-claims:
	$(PYTHON) scripts/check_claims.py

docs-build:
	$(GRAPHARCH) build --strict --output "$(OUTPUT_ROOT)"
