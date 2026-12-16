# Contributing

1. Pick a story from the sprint board (GitHub Projects). One story = one branch = one pull request.
2. Branch from `main`: `feature/ETH-01-date-conversion`, `fix/GRD-06-close-grade-check`.
3. Commit messages: `type(scope): summary`, for example `feat(ethcal): add Pagume validation`.
   Types: feat, fix, test, docs, refactor, chore.
4. Run `make test` and `make lint` before pushing. Install hooks once: `pip install pre-commit && pre-commit install`.
5. Open a pull request using the template. CI must be green. Merge with "squash".
6. After merge, the demo on Render redeploys when CI passes.

Rules for code: dates stored as Gregorian, every model has `company_id`, access rights and record rules for
every new model, tests tagged `weyra`, no business logic in views.
