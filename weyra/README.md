# Weyra School Management System

School management ERP for Ethiopian private schools (KG to Grade 12), built on **Odoo 18 Community**.
Ethiopian calendar, flexible grade structure (grow and shrink), report cards, fees with **Chapa** online payment.

* Requirements: `docs/` (SRS), backlog and sprints: `docs/agile/`
* Dev environment: Docker. Demo environment: Render.

## Quick start (local, Docker)

```bash
cp .env.example .env        # or: make env
make build                  # build the dev image (first time: a few minutes)
make init                   # create database weyra_dev and install modules
make up                     # start Odoo + PostgreSQL
# open http://localhost:8069   (login: admin / admin - dev only)
make test                   # run all Weyra tests
make logs                   # follow the log
```

Edit Python code, then `make restart`. Edit XML views, then refresh the browser (`--dev=xml,qweb`).
Update a module after changing models: `make update m=weyra_base`.

## Repository layout

```
addons/            Odoo modules (weyra_*)
docker/            Dockerfile, dev odoo.conf, Render entrypoint
scripts/           test runner and helpers
docs/              SRS, architecture, ADRs, agile files, deployment guides
.github/           CI workflow, PR and issue templates
render.yaml        Render Blueprint (demo environment)
docker-compose.yml local development stack
Makefile           everyday commands (make help)
```

## How we work

Small stories, a green `make test` before every commit, short-lived branches, CI on every pull request,
automatic demo deploy from `main`. Read `docs/agile/WORKFLOW.md`.

## License

Odoo modules are marked `LGPL-3`. Decide your final licence and business model before sharing code.
