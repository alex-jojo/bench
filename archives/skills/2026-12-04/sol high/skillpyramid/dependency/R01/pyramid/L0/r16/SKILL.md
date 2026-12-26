---
name: dependency-r01-r16
description: |
  Provisional skill: Reuse supplied outputs and check prerequisites before mapping
---

## Provisional skill: Reuse supplied outputs and check prerequisites before mapping

Plan from `starting_stock` and the requested deliverable. Skip processing already supplied or completed: repeating it or calling a tool with a missing prerequisite voids the candidate. Inspect only if the worksheet state is unclear; inspection costs a call. For a totals delivery, map `source_rows` to `mapped_rows`, then aggregate to `store_totals` and publish. Each transformation replaces its input, so stop at the requested output.

**R16 — what worked:** `period_expanded` and `store_expanded` were supplied. `expand_account` exposed `source_rows`, and `index_accounts` produced `account_index` without `dictionary_attached`. Both receipts showed `processing_completed` and reward `+1`. The inspection added no output.

**R16 — what failed:** `map_lines` irreversibly voided the candidate with `source_rows` and `account_index` present, `dictionary_attached` absent, and five work units available before the call. That exact state was insufficient for mapping; lack of work units was not the cause. The missing dictionary is the leading explanation, but the receipt did not name the prerequisite. It does not establish whether attaching the dictionary would suffice, whether mapping requires the index, or which other operation orders are legal.

For the same starting stock and totals request, the inferred six-call plan is `expand_account` → `index_accounts` → `load_dictionary` → `map_lines` → `aggregate` → `publish`. It matches R16’s reported minimum, but only expansion and indexing were demonstrated. No report was accepted (`terminal.task_success: false`).
