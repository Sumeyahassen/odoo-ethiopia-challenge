# Weyra developer shortcuts. Run `make help`.
SHELL := /bin/bash
-include .env
ODOO_DB ?= weyra_dev
INIT_MODULES ?= weyra_ethcal
m ?= $(INIT_MODULES)

.PHONY: help env up down restart logs build init update test lint format shell psql scaffold reset

help: ## Show this help
	@grep -E '^[a-zA-Z_-]+:.*?## ' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  %-10s %s\n", $$1, $$2}'

env: ## Create .env from the example
	@test -f .env || cp .env.example .env

build: env ## Build the dev image
	docker compose build

up: env ## Start Odoo + PostgreSQL (http://localhost:8069)
	docker compose up -d

down: ## Stop everything
	docker compose down

restart: ## Restart Odoo (needed after Python changes)
	docker compose restart odoo

logs: ## Follow Odoo logs
	docker compose logs -f odoo

init: env ## Create the dev database and install modules (m=a,b)
	docker compose run --rm odoo odoo -d $(ODOO_DB) -i $(m) --without-demo=all --stop-after-init

update: ## Update modules in the dev database (m=a,b)
	docker compose run --rm odoo odoo -d $(ODOO_DB) -u $(m) --stop-after-init

test: env ## Run all Weyra tests in a throw-away database
	bash scripts/run_tests.sh

lint: ## Run linters (ruff via pre-commit)
	pre-commit run --all-files

format: ## Auto-format Python code
	ruff format addons && ruff check --fix addons

shell: ## Odoo shell on the dev database
	docker compose run --rm odoo odoo shell -d $(ODOO_DB)

psql: ## psql on the dev database
	docker compose exec db psql -U $${POSTGRES_USER:-odoo} -d $(ODOO_DB)

scaffold: ## Create an addon skeleton: make scaffold name=weyra_base
	docker compose run --rm --user root odoo odoo scaffold $(name) /mnt/extra-addons
	sudo chown -R $$USER:$$USER addons/$(name)

reset: ## DANGER: delete the dev database volume
	docker compose down -v
