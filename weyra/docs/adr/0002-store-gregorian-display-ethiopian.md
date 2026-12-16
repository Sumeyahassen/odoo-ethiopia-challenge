# ADR 0002: Store Gregorian dates, display Ethiopian

**Status:** accepted

**Decision:** All date fields stay standard Odoo `Date`/`Datetime` (Gregorian). The Ethiopian date is computed for display, input widgets and reports by `weyra_ethcal`.

**Why:** Odoo search, accounting and reporting depend on Gregorian dates.

**Consequences:** every printed document must call the Ethiopian formatter. Tests cover leap years and Pagume.
