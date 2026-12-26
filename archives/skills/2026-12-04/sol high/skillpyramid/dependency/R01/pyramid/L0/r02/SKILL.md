---
name: dependency-r01-r02
description: |
  Store handoff: expand only as far as the requested key
---

## Store handoff: expand only as far as the requested key

Use `starting_stock` and the work order to plan the shortest legal path. Reuse supplied outputs, open groups from the outermost exposed layer inward, and stop processing once the requested key is materialized. Don’t rerun supplied or completed operations or probe with an expansion whose prerequisite may be missing: either can void the candidate. Inspect only when it resolves uncertainty worth an extra call.

**Verified for R02.** Starting with `base_worksheet` and `account_index`, `expand_period` produced `period_expanded`, then `expand_store` produced `store_expanded` (steps 2–3, both `processing_completed`, reward `+1`). `publish` was accepted and `terminal.task_success` was `true`. The run used two work units and four calls; the terminal minimum was three calls, so the opening inspection was extra despite its zero work-unit cost.

**Limits.** R02 rules out a two-call completion and shows that account expansion, dictionary loading, mapping, and aggregation were unnecessary for this handoff. It does not show what receipt a store-first attempt would get, whether the supplied `account_index` was required or incidental, or whether another batch exposes the same group order.
