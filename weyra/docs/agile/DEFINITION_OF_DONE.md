# Definition of Done

A story is done only when all of these are true:

- [ ] Acceptance criteria are demonstrated in the browser
- [ ] Automated tests written and `make test` is green (tests tagged `weyra`)
- [ ] `make lint` is clean
- [ ] New models have access rights (`ir.model.access.csv`) and record rules (school isolation by `company_id`)
- [ ] Texts are translatable; Ethiopian date shown where a date is visible to users
- [ ] Demo data updated if the story changes what the demo school shows
- [ ] CHANGELOG and backlog updated
- [ ] Pull request merged, CI green, demo on Render still works (health check OK)

# Definition of Ready (before a story enters a sprint)

- [ ] Linked to an SRS requirement ID
- [ ] Acceptance criteria written as Given / When / Then
- [ ] Split so that it takes one day or less (otherwise split it)
- [ ] No open question that blocks it
