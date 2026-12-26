---
name: dependency-r01-r10
description: |
  Reporting-line detail: reuse supplied outputs and preserve mapped rows
---

## Reporting-line detail: reuse supplied outputs and preserve mapped rows

Plan from `starting_stock` and the requested output, not the listed tool order. Reuse supplied outputs: repeating a processing operation or attempting one without its prerequisites voids the only candidate. Expand only the outermost remaining group. For a `mapped_rows` deliverable, publish after mapping; aggregation would replace the requested rows with totals. Inspect only if the worksheet state is unclear, since inspection still costs a call.

**Verified route (R10).** With `period_expanded` and `account_index` supplied, `expand_store` → `load_dictionary` → `expand_account` → `map_lines` → `publish` was accepted in the minimum five calls. Each processing step completed with reward 1. The account expansion exposed `source_rows`, mapping replaced them with `mapped_rows`, and publication was accepted (`terminal.task_success: true`).

**What R10 rules out—and what it leaves open.** Step 2 attached the dictionary before either `account_expanded` or `source_rows` was available, so neither was required for dictionary loading in that state. Loading before `expand_store` was not tested: dictionary loading may be independent of that expansion, or it may depend on an output already present in step 2. Likewise, mapping succeeded with source rows, the dictionary, and the supplied index all present; the run does not isolate which of those inputs are enforced prerequisites.
