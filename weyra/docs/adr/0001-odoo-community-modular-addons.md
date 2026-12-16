# ADR 0001: Odoo 18 Community with separate Weyra addons

**Status:** accepted

**Decision:** Build Weyra as separate addons (`weyra_*`) on Odoo 18 Community. No Enterprise modules, no core patches.

**Why:** free for schools, upgradeable, small modules are easy to test and release one at a time.

**Consequences:** bank reconciliation, spreadsheet dashboards and IAP SMS are not available, so Weyra builds its own.
