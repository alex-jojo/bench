---
name: dependency-r01-r07
description: |
  Provisional skill: Reuse supplier outputs before processing
---

# Provisional skill: Reuse supplier outputs before processing

Start with the work order’s `starting_stock` and plan only the missing steps needed for the requested deliverable. Use receipts to track what is still available: mapping replaces `source_rows`, and aggregation replaces `mapped_rows`. Open groups only in exposed outermost order. Under the public rules, repeating a supplied or completed operation, or attempting one with a missing prerequisite, voids the candidate. Skip inspection when the stock and receipts already establish the worksheet state.

**Verified in R07:** For signed totals by period, store, and reporting line, the supplier had already supplied all three expansions, `source_rows`, and `account_index`. `load_dictionary` added `dictionary_attached`; `map_lines` replaced `source_rows` with `mapped_rows`; `aggregate` replaced `mapped_rows` with `store_totals`. Each processing receipt reported completion and reward `+1`. `publish` was accepted with reward `+1` and `terminal.task_success: true`. The terminal reported four calls as optimal.

**Scope:** R07 rules out needing a fresh index, another expansion, an inspection, or fewer than four calls under those recorded conditions. It does not test whether mapping would work without the supplied index or expansions: they may have satisfied prerequisites, or some may have been incidental. The accepted order likewise does not establish which alternative orderings would work with different stock.
