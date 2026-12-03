---
name: dependency-r01-r12
description: |
  Plan dictionary handoffs from starting stock
---

# Plan dictionary handoffs from starting stock

Reuse supplied outputs and work backward from `dictionary_attached`. Treat `index_accounts → load_dictionary → publish` as the leading plan when the index is missing, but verify prerequisites from the work order and known worksheet state before processing. Don’t replay supplied operations or expand groups by default. Inspect only when it resolves a state uncertainty; it costs a call. Publish once the requested output is present.

**What R12 establishes:** Starting with `base_worksheet` and `period_expanded`, `expand_store` and then `expand_account` both completed, exposing `source_rows` without producing `account_index`. With five work units left, `load_dictionary` irreversibly voided that candidate. The expansions were legal, but they did not make dictionary loading legal in that state. Their zero rewards did not negate their completion. No publication occurred, and `terminal.task_success` was false.

**What remains untested:** R12 reports a three-call minimum and two new required outputs, ruling out a need for **both** expansions before loading and publishing in that order. The missing index is a plausible explanation for the failure, not a confirmed prerequisite diagnosis. R12 did not try indexing from starting stock or loading earlier, so it neither validates the proposed three-call plan nor rules out a different prerequisite or an effect of the worksheet state.
