# ADR 0003: Chapa hosted checkout with server-side verification

**Status:** accepted

**Decision:** Online fee payments use Chapa hosted checkout. An invoice is credited only after Weyra checks the webhook signature and calls Chapa's verify API (status, amount, currency, tx_ref).

**Why:** card and wallet data never touch Weyra, and forged webhooks cannot create payments.

**Consequences:** each school needs its own Chapa merchant account. Confirm API details in the official Chapa documentation before Sprint 10.
