---
name: dependency-r01-r06
description: |
  Provisional skill: Reuse supplied outputs and publish at the requested detail level
---

## Provisional skill: Reuse supplied outputs and publish at the requested detail level

Plan from the required output and `starting_stock`, not the tool list. Reuse supplied and completed outputs: repeating processing or attempting it without a prerequisite voids the candidate under the public rules. If expansion is needed, open only the outermost remaining group. Skip inspection when the worksheet state is already clear; it costs a call even though it uses no work units.

**Verified in R06:** With all three groups already expanded and `source_rows` present, `index_accounts` → `load_dictionary` → `map_lines` → `publish` was an optimal four-call path to reporting-line detail. Steps 1–3 each completed with reward `1`, adding `account_index`, `dictionary_attached`, and `mapped_rows` respectively; mapping replaced `source_rows`. Step 4 was accepted, and the terminal record confirms `task_success: true`, three new required outputs, and `actual_calls = minimum_total_calls = 4`. Stop at `mapped_rows` for this deliverable: aggregation would replace the requested detail with `store_totals`.

**Scope:** R06 rules out a shorter accepted route under its recorded conditions; re-expansion, inspection, and aggregation were not needed. It does not prove that indexing must precede dictionary loading: the reverse order was not tested, and the two may be independent or indexing may be a prerequisite. Likewise, the run does not show whether omitting a required output would fail during processing or only at publication. Use the receipts to track progress and `terminal.task_success` to confirm acceptance.
