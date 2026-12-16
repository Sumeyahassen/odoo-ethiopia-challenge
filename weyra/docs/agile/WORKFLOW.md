# Working agreement (Scrum-lite for a small team or a solo developer)

## Rhythm
* **Sprint length:** 2 weeks (use 1 week if you work alone, to get feedback faster).
* **Sprint planning (1 hour):** pick stories from the top of the backlog. Each story is one day or less.
* **Daily check (10 minutes, even alone, write it down):** done yesterday, plan today, blockers.
* **Sprint review (30 minutes):** demo the working software on the Render demo, ideally to a school person.
* **Retrospective (20 minutes):** one thing to keep, one to change.
* **Board:** GitHub Projects with columns Backlog, Ready, In progress, Review, Done.

## The small-step loop (repeat for every story)
1. Take the top story from "Ready". Move it to "In progress".
2. `git switch -c feature/<ID>-short-name`
3. Write a failing test first (or at least write the acceptance check you will run).
4. Write the smallest code that passes. `make test`
5. Run it in the browser (`make up`) and check the acceptance criteria by hand.
6. `make lint`, commit (`feat(base): ...`), push, open a pull request.
7. CI runs lint + tests + image build. Fix until green. Merge (squash).
8. Render redeploys the demo. Open the demo URL and check `/web/health` and the new feature.
9. Move the story to Done. Update `docs/agile/PRODUCT_BACKLOG.md` if scope changed.

Never work on more than two stories at once. Never leave `main` red.

## Branches and releases
* `main` is always deployable and is what the Render demo runs.
* Short-lived branches: `feature/`, `fix/`, `docs/`. Delete after merge.
* Tag at the end of each sprint: `git tag v0.<sprint>.0 && git push --tags`.

## CI/CD pipeline
```
push / pull request
   |-- lint          (pre-commit: ruff, yaml/xml checks)
   |-- Odoo tests    (docker compose + scripts/run_tests.sh)
   `-- image build   (default Dockerfile stage = what Render runs)
          |
   merge to main + checks pass
          |
   Render builds the image and deploys (autoDeployTrigger: checksPass)
          |
   health check /web/health  ->  demo live
```
CI = continuous integration on GitHub Actions (`.github/workflows/ci.yml`).
CD = Render deploys automatically from `main` when checks pass (`render.yaml`).

## Environments
| Environment | Where | Data | Purpose |
|---|---|---|---|
| Local | Docker Compose | `weyra_dev`, throw-away | daily development |
| CI | GitHub Actions | temporary database | automatic checks |
| Demo | Render | demo school data | show to schools and investors |
| Pilot / Production | later (SaaS or school server) | real data, backups | real schools |
