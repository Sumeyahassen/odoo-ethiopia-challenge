# Weyra addons

One folder per Odoo module. Build order follows the sprint plan (`docs/agile/SPRINT_PLAN.md`).

| Module | Status | Sprint |
|---|---|---|
| `weyra_ethcal` | done (first slice) | 1 |
| `weyra_base` | planned | 2-4 |
| `weyra_student` | planned | 5 |
| `weyra_staff` | planned | 6 |
| `weyra_attendance` | planned | 6 |
| `weyra_exam` | planned | 7-8 |
| `weyra_fee` | planned | 9 |
| `weyra_chapa` | planned | 10 |
| `weyra_sms`, `weyra_portal`, `weyra_report`, `weyra_dashboard` | planned | Release 2 |

Create a new module skeleton with `make scaffold name=weyra_base`, then add `tests/` and tag every test class with `@tagged("weyra")`.

Module layout:

```
weyra_xxx/
  __manifest__.py   __init__.py
  models/  wizards/  views/  security/  data/  demo/  report/  controllers/  static/  tests/  i18n/
```
