.DEFAULT_GOAL := help

PYTHON ?= python3
RUN_PYTHON ?= .venv/bin/python
PDF_PYTHON ?= $(RUN_PYTHON)
PDF_OUTPUT ?= dist/pdf/jenosize-candidate-submission.pdf
PDFTOPPM ?= pdftoppm
ZIP_OUTPUT ?= dist/jenosize-submission.zip
DOCKER ?= docker
DOCKER_IMAGE ?= jenosize-pilot:local
DOCKER_RUN_FLAGS := --rm --network none --read-only --cap-drop ALL --security-opt no-new-privileges --tmpfs /tmp:rw,nosuid,nodev,noexec,size=16m
TICKET ?= examples/tickets/delivery.json
KB ?= examples/knowledge_base.json
PROJECT_RECORD := docs/planning/PROJECT_RECORD.md

.PHONY: help plan pilot-plan ops-plan client-update checklist check-estimates status check-docs setup run demo test setup-pdf pdf render-pdf verify package check-package docker-build docker-demo docker-test

help: ## Show available commands
	@printf '%s\n' 'Available commands:' '  make help        Show this help' '  make plan        Print requirements, scope, and delivery plan' '  make pilot-plan  Print Phase 1 pilot scope and decision plan' '  make status      Show phase completion' '  make check-docs  Verify tracking structure and documentation links' '  make setup       Create .venv and install the local package' '  make run         Draft or route TICKET (default: delivery fixture)' '  make demo        Run all three fictional examples' '  make test        Run the two automated evidence-routing checks'
	@printf '%s\n' '  make ops-plan         Print staffing, cost, and operating plan' '  make client-update    Print the fictional auto-send response' '  make checklist        Print reusable release/handover checklist' '  make check-estimates  Recalculate fictional capacity and cost allowances'
	@printf '%s\n' '  make docker-build Build optional local CLI/test image' '  make docker-demo  Build and run all three examples in containers' '  make docker-test  Build and run automated checks in a container' 'Docker options: DOCKER=docker DOCKER_IMAGE=jenosize-pilot:local'
	@printf '%s\n' '  make setup-pdf    Install optional PDF dependencies (after setup)' '  make pdf          Build the eight-page submission' '  make render-pdf   Render PDF pages to build/pdf-preview/ (requires Poppler)' '  make verify       Run tests, tracking/estimate checks and PDF inspection' '  make package      Verify and create ZIP + integrity manifest/checksum' '  make check-package Check archive integrity against current workspace' '' 'Options: PYTHON=python3 RUN_PYTHON=.venv/bin/python TICKET=path KB=path' 'PDF options: PDF_PYTHON=interpreter PDF_OUTPUT=path PDFTOPPM=path' 'ZIP option: ZIP_OUTPUT=path (packages the canonical PDF under dist/pdf/)'

setup: ## Create a virtual environment and install this package in editable mode
	@"$(PYTHON)" -c 'import sys; sys.exit("Python 3.10+ is required") if sys.version_info < (3, 10) else None'
	@"$(PYTHON)" -m venv .venv
	@"$(RUN_PYTHON)" -m pip install -e .
	@printf '%s\n' 'Setup complete. Run make demo.'

run: ## Process one fictional ticket
	@"$(RUN_PYTHON)" -m pilot --ticket "$(TICKET)" --kb "$(KB)"

demo: ## Demonstrate both supported categories and manual fallback
	@"$(RUN_PYTHON)" -m pilot --ticket examples/tickets/delivery.json --kb "$(KB)"
	@"$(RUN_PYTHON)" -m pilot --ticket examples/tickets/returns.json --kb "$(KB)"
	@"$(RUN_PYTHON)" -m pilot --ticket examples/tickets/unsupported.json --kb "$(KB)"

test: ## Verify supported drafts and manual fallback through the CLI
	@"$(RUN_PYTHON)" -m unittest discover -s tests -p 'test_*.py' -v

docker-build: ## Optional reproducible CLI/test image; no application dependencies
	@"$(DOCKER)" build --tag "$(DOCKER_IMAGE)" .

docker-demo: docker-build ## Run both policy examples and manual fallback
	@"$(DOCKER)" run $(DOCKER_RUN_FLAGS) "$(DOCKER_IMAGE)"
	@"$(DOCKER)" run $(DOCKER_RUN_FLAGS) "$(DOCKER_IMAGE)" python -m pilot --ticket examples/tickets/returns.json
	@"$(DOCKER)" run $(DOCKER_RUN_FLAGS) "$(DOCKER_IMAGE)" python -m pilot --ticket examples/tickets/unsupported.json

docker-test: docker-build ## Run existing CLI-level checks in the same image
	@"$(DOCKER)" run $(DOCKER_RUN_FLAGS) "$(DOCKER_IMAGE)" python -m unittest discover -s tests -p 'test_*.py' -v

setup-pdf: ## Install local package with optional pinned authoring dependencies
	@"$(PDF_PYTHON)" -m pip install -e '.[pdf]'

pdf: ## Build the eight-page PDF and enforce page count/flow
	@"$(PDF_PYTHON)" scripts/build_pdf.py --output "$(PDF_OUTPUT)"

render-pdf: ## Render the current PDF for manual visual review
	@mkdir -p build/pdf-preview
	@"$(PDFTOPPM)" -scale-to 1600 -png "$(PDF_OUTPUT)" build/pdf-preview/submission

verify: check-docs check-estimates test ## Automated checks; does not replace visual/personal review
	@"$(PDF_PYTHON)" scripts/delivery.py verify --pdf "$(PDF_OUTPUT)"

package: verify ## Package only explicit deliverables and verify every member
	@"$(PDF_PYTHON)" scripts/delivery.py package --archive "$(ZIP_OUTPUT)"

check-package: ## Verify archive integrity and current-workspace identity
	@"$(RUN_PYTHON)" scripts/delivery.py check-archive --archive "$(ZIP_OUTPUT)"

plan: ## Print the project record
	@cat "$(PROJECT_RECORD)"

pilot-plan: ## Print the Phase 1 pilot plan
	@cat docs/planning/PILOT_PLAN.md

ops-plan: ## Print the Phase 4 operating plan
	@cat docs/planning/OPERATIONS_PLAN.md

client-update: ## Print the fictional client update without sending
	@cat docs/planning/CLIENT_UPDATE.md

checklist: ## Print the reusable release checklist
	@cat docs/planning/RELEASE_CHECKLIST.md

check-estimates: ## Recalculate fictional planning allowances and capacity
	@"$(RUN_PYTHON)" scripts/check_estimates.py

status: ## Show phase completion
	@"$(PYTHON)" -c 'from pathlib import Path; print("\n".join(line for line in Path("$(PROJECT_RECORD)").read_text().splitlines() if line.startswith(("- [ ] Phase ", "- [x] Phase "))))'

check-docs: ## Verify tracking structure and local Markdown links
	@"$(PYTHON)" scripts/check_docs.py
