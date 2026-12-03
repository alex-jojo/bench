---
name: dependency-r01-r08
description: |
  Skill: Publish original postings without transforming them
---

## Skill: Publish original postings without transforming them

For a source posting register, aim for `source_rows`: one original posting per row with its period, store, source account, and signed amount. Reuse `starting_stock` and completed outputs. Expand only the outermost remaining group, then publish as soon as `source_rows` is available. Do not map or aggregate for this deliverable: mapping replaces `source_rows`, and aggregation replaces `mapped_rows`. Avoid speculative processing calls; repeating an operation or calling it without a prerequisite voids the candidate.

**Verified route — R08.** With `base_worksheet`, `account_index`, and `dictionary_attached` supplied, `expand_period` → `expand_store` → `expand_account` all completed with reward +1. `source_rows` first appeared in the third receipt. `publish` was accepted with reward +1, and the terminal confirmed `task_success: true` and an optimal four calls, using three work units. No inspection, index rebuild, dictionary load, mapping, or aggregation was needed in this case.

**Limits.** The supplied stock alone did not expose `source_rows` in R08, and the terminal rules out a shorter accepted route for that order. The run does not show whether the supplied index or dictionary was a prerequisite, whether `source_rows` appeared specifically because the account group opened or because the last group opened, or whether a different worksheet exposes groups in the same order. Follow the worksheet’s nesting, not the tool-list order or a fixed sequence inferred from R08.
