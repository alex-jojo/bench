---
name: dependency-r01-r03
description: |
  Skill: Open groups in worksheet order, then publish the requested output
---

## Skill: Open groups in worksheet order, then publish the requested output

Start from `starting_stock` and update your plan from each receipt’s `available_outputs`. Reuse supplied outputs and open only the outermost remaining group. Never retry completed processing or guess at a missing prerequisite: either mistake can void the only candidate. Skip inspection when the work order and receipts already establish the next action. Once the worksheet meets the deliverable, publish; processing rewards are not proof of acceptance.

**Recorded case (R03, account handoff).** Starting with only `base_worksheet`, `expand_period` → `expand_store` → `expand_account` each completed with reward `+1`. The third receipt first showed both `account_expanded` and `source_rows`. `publish` was accepted, and the terminal reported `task_success: true` and `minimum_total_calls: 4`. Thus the three expansions and publication were sufficient and optimal. The outermost-only rule rules out opening account first in this layout, and the accepted run rules out indexing, dictionary loading, mapping, aggregation, or inspection being necessary for this handoff.

**Limits.** R03 does not establish the same nesting or required calls for different supplier layouts or starting stock. It also does not distinguish whether `source_rows` appeared because the account group was opened specifically or because the final remaining group was opened. Mapping and aggregation prerequisites were not tested.
