# Sprint plan (Release 1)

Each sprint ends with something you can **see working** and a **check** you run before moving on.
Every task is half a day or less. If a task is bigger, split it.

## Sprint 0: Foundation
**Goal:** an empty Odoo with Weyra addons runs locally, in CI and on Render.
| # | Task | Check |
|---|---|---|
| 1 | Rename folder to `weyra`, `git init`, push to GitHub (private) | repo visible on GitHub |
| 2 | `make build && make init && make up` | http://localhost:8069 opens, module `weyra_ethcal` installed |
| 3 | `make test` | 5 tests pass |
| 4 | Install hooks: `pip install pre-commit && pre-commit install` | commit runs ruff |
| 5 | Push, open a PR | CI: lint, Odoo tests and image build are green |
| 6 | Branch protection on `main` (PR + CI required) | direct push to main is blocked |
| 7 | Deploy to Render with the Blueprint (see `docs/deploy/RENDER.md`) | `https://<name>.onrender.com/web/health` returns pass |
**Demo:** the Odoo login page on the Render URL.

## Sprint 1: Ethiopian calendar (`weyra_ethcal`)
**Goal:** ETH-01, ETH-02, ETH-04, ETH-05, ETH-06, ETH-07 foundations.
| # | Task | Check |
|---|---|---|
| 1 | Conversion utility and tests (done in scaffold) | tests green |
| 2 | Mixin that adds `eth_year` / `eth_month` stored fields for any date field | unit test on a demo model |
| 3 | QWeb helper `eth_date(d)` for reports | a test report prints Tahsas 7, 2019 |
| 4 | Form widget showing Ethiopian equivalent next to the date picker | visible in browser |
| 5 | Amharic month names in `i18n/am.po` | language switch changes names |
**Demo:** a form where choosing a date shows its Ethiopian date.

## Sprint 2: School setup (`weyra_base` part 1)
**Goal:** SET-01..05, SEC-01..04 basics.
| # | Task | Check |
|---|---|---|
| 1 | Create `weyra_base`; extend company with school fields | fields visible on company form |
| 2 | Models `weyra.academic.year`, `term` with Ethiopian year and state | create 2019 E.C. with 2 terms |
| 3 | Constraint: year dates must match Ethiopian year start (warning if not) | test |
| 4 | Subjects with Amharic and English names | CRUD works |
| 5 | Security groups (Director, Vice Director, Unit Leader, Registrar, Cashier, Teacher) + menus | each group sees its menus |
| 6 | Multi-company record rules | school A cannot see school B (test) |
**Demo:** create a school and an academic year.

## Sprint 3: Flexible grades (`weyra_base` part 2)
**Goal:** GRD-01..05, GRD-13.
| # | Task | Check |
|---|---|---|
| 1 | `weyra.grade.level` master data (Nursery, KG1-3, Grade 1-12, level type, next level) | 16+ records loaded on install |
| 2 | `weyra.level.config` (first and last grade per year) with contiguity validation | test: gap is rejected |
| 3 | `weyra.grade.offering` (unique per school, year, grade) and `weyra.section` | create KG-4 for 2019 |
| 4 | **Add Grades** wizard (pick grades, section counts, apply level template) | add Grade 5-6 for 2020 |
| 5 | **Copy from last year** | 2020 starts with 2019 structure |
| 6 | Go-live checklist on the offering | shows missing fee structure and teachers |
**Demo:** school grows from KG-4 to KG-6 without code.

## Sprint 4: Close Grade (reduce grades)
**Goal:** GRD-06..12.
| # | Task | Check |
|---|---|---|
| 1 | Rule: only future years can be closed | test |
| 2 | Impact analysis screen (students, sections, subjects; fees and teachers when those modules exist) | numbers match test data |
| 3 | Actions: phase out, graduate, archive sections | test each path |
| 4 | Director approval step and `weyra.grade.closure` audit record | audit row created |
| 5 | Closed grade blocks admission | test |
| 6 | Demo data: "Selam Academy" KG-4 (2019), Grade 5-6 (2020), then closure of 6 | scenario test passes |
**Demo:** grow, then shrink, with old data intact.

## Sprint 5: Students (`weyra_student`)
**Goal:** STU-01..13.
Tasks: student and guardian models; admission states; enrollment (year, offering, section, capacity); sibling detection; Excel import; Promotion Wizard; transfer out with certificate.
**Check:** import 50 students from Excel, enroll them, promote at year end, Grade 4 students go to Grade 5 only when it is open.

## Sprint 6: Staff and attendance (`weyra_staff`, `weyra_attendance`)
**Goal:** STF-01..04, STF-08, ATT-01, ATT-05.
Tasks: teacher as employee, create user from employee, homeroom teacher per section, teaching assignment, record rules (teacher sees own sections); daily attendance sheet; monthly summary by Ethiopian month.
**Check:** a teacher logs in and sees only assigned sections.

## Sprint 7: Marks (`weyra_exam` part 1)
**Goal:** EXM-01..09, EXM-16.
Tasks: grading scheme per level type; assessment types and weights; mark entry and Excel import; workflow draft, submitted, reviewed, approved, published; read-only after publish; completion tracker.
**Check:** published marks cannot be edited; KG uses skill levels.

## Sprint 8: Results and report cards (`weyra_exam` part 2)
**Goal:** EXM-04, EXM-05, EXM-10..12.
Tasks: totals, average, rank with ties, pass or fail; QWeb report card in Amharic and English with Ethiopic font and Ethiopian dates; roster; transcript.
**Check:** PDF of a 50-student section is generated, Amharic text renders correctly.

## Sprint 9: Fees (`weyra_fee`)
**Goal:** FEE-01..08, FEE-11, FEE-13.
Tasks: fee structure per offering; monthly invoice generation by Ethiopian month; unique payment reference; discounts with approval; payment record with unique transaction ID; receipt with QR; aging report.
**Check:** duplicate transaction ID is rejected; arrears report matches test data.

## Sprint 10: Chapa (`weyra_chapa`)
**Goal:** CHA-01..12, CHA-15, CHA-19..21.
Tasks: provider settings per school (test mode first); initialize and redirect; payment link per invoice; webhook with signature check; verify call; idempotency; pending re-check job; cashier transaction list.
**Check (Chapa test mode):** pay an invoice, invoice becomes paid only after verification; wrong signature and repeated webhook create no payment.
**Before starting:** read the official Chapa documentation and create a test account.

## Sprint 11: Demo hardening
Tasks: complete "Selam Academy" demo data, role walkthrough script, performance check with 500 students, backup test, fix feedback from the first school visit.
**Check:** a non-developer completes the full scenario (enroll, attend, mark, report card, invoice, Chapa payment) on the Render demo.

## After Release 1
Portal, SMS, statement matching, dashboards (Release 2), then optional modules.
