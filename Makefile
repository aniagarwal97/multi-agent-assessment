.DEFAULT_GOAL := help

PYTHON ?= python3
RUN_PYTHON ?= .venv/bin/python
DOCKER ?= docker
DOCKER_IMAGE ?= jenosize-pilot:local
DOCKER_RUN_FLAGS := --rm --network none --read-only --cap-drop ALL --security-opt no-new-privileges --tmpfs /tmp:rw,nosuid,nodev,noexec,size=16m
TICKET ?= examples/tickets/delivery.json
KB ?= examples/knowledge_base.json

.PHONY: help checklist check-docs setup run demo test verify docker-build docker-demo docker-test

help: ## Show available commands
	@printf '%s\n' 'Available commands:' '  make help        Show this help' '  make check-docs  Verify documentation links' '  make setup       Create .venv and install the local package' '  make run         Draft or route TICKET (default: delivery fixture)' '  make demo        Run all three fictional examples' '  make test        Run the two automated evidence-routing checks'
	@printf '%s\n' '  make checklist   Print reusable release/handover checklist'
	@printf '%s\n' '  make docker-build Build optional local CLI/test image' '  make docker-demo  Build and run all three examples in containers' '  make docker-test  Build and run automated checks in a container' 'Docker options: DOCKER=docker DOCKER_IMAGE=jenosize-pilot:local'
	@printf '%s\n' '  make verify      Run tests and documentation checks' '' 'Options: PYTHON=python3 RUN_PYTHON=.venv/bin/python TICKET=path KB=path'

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

verify: check-docs test ## Check the runnable repository

checklist: ## Print the reusable release checklist
	@cat docs/RELEASE_CHECKLIST.md

check-docs: ## Verify local Markdown links
	@"$(PYTHON)" scripts/check_docs.py
