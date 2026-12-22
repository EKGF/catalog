GRAPHARCH ?= grapharch
OUTPUT_ROOT ?= output/grapharch

PYTHON ?= python3

.PHONY: all check-stories docs-build
all: docs-build

# Runs the query of every story on its sample data. Needs scripts/requirements.txt.
check-stories:
	$(PYTHON) scripts/check_stories.py

docs-build:
	$(GRAPHARCH) publication build-site --strict \
		--source . --definitions .grapharch/project.ttl \
		--project urn:catalog --target urn:catalog:site \
		--output-root "$(OUTPUT_ROOT)"
