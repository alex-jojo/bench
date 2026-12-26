---
name: dependency-r01-r09
description: |
  Provisional skill: Deliver a supplied-batch account index
---

## Provisional skill: Deliver a supplied-batch account index

When the deliverable is `account_index` and starting stock matches R09 (`base_worksheet`, `period_expanded`, `store_expanded`), plan `index_accounts` → `publish`. Reuse supplied outputs even when `episode_completed_operations` is empty. Skip inspection if the starting stock already resolves the plan: inspection costs a call, and repeating supplied processing can void the candidate.

**Evidence (R09):** `inspect` confirmed the starting stock and earned 0 reward. `expand_account` succeeded and exposed `account_expanded` and `source_rows`, also earning 0. `index_accounts` then produced the index (+1), and `publish` accepted it (+1; `terminal.task_success: true`). The four-call run was valid but not optimal: `minimum_total_calls: 2`. With one call reserved for publication and `index_accounts` named as the index producer, the reported minimum rules out needing a separate inspection or account expansion to expose `source_rows` in this case.

**Limits:** The two-call path is inferred from the reported minimum, not directly observed. R09 does not establish whether indexing depends on either supplied expansion or would work from the base worksheet alone. Do not generalize this shortcut to different starting stock or deliverables.
