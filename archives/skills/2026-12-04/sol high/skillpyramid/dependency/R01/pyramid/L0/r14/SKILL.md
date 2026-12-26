---
name: dependency-r01-r14
description: |
  Source posting register: reuse supplier outputs and preserve raw rows
---

## Source posting register: reuse supplier outputs and preserve raw rows

Plan from `required_output` and `starting_stock`, not the tool listing or the list of operations performed during the order. A supplied `account_index` is already available even if `episode_completed_operations` is empty. Do not rebuild it. Open only the exposed outermost group, and publish once `source_rows` contains one original posting per row with its period, store, source account, and signed amount. Do not map or aggregate for this deliverable: mapping replaces the source rows, and aggregation produces totals rather than individual postings. Inspect only if it resolves uncertainty; it costs a call.

**What R14 establishes.** Step 1 confirmed the supplied index and an empty operation history. Step 2 applied `expand_period`, added `period_expanded`, and earned reward 1 without rebuilding the index. Step 4 then attempted `index_accounts` and irreversibly voided the candidate despite remaining work units. This rules out safely rebuilding the supplied index at that point; it does not establish whether the index was a prerequisite for expansion or what to do when no index is supplied.

**What remains unverified.** R14 reports a four-call minimum and three new required outputs, consistent with three group openings followed by publication. Only the period opening was observed; the order of the remaining store and account openings was not tested. The run used four calls but ended scrapped with `task_success: false` and no publication. A successful processing receipt is not an accepted delivery.
