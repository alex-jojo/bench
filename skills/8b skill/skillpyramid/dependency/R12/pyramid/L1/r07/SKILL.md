---
name: dependency-r12-r07
description: |
  Generate store totals using dictionary-mapped data with reusable dictionary loading
---

# Store Totals Generation via Dictionary Mapping

## Purpose
Generate store totals by mapping source data through an attached dictionary, aggregating results, and publishing the final output.

## When to Use
When creating store totals from source data requiring dictionary-based mapping, with pre-existing expanded account, period, and store groups.

## Inputs / Expected Context
- Base worksheet with `account_expanded`, `period_expanded`, and `store_expanded` in `starting_stock`
- No existing `dictionary_attached` or `mapped_rows` outputs
- `account_index` available in `starting_stock` or `available_outputs`

## Workflow
[reuse skill: load-dictionary | when: dictionary_attached missing | provides: dictionary linkage]
1. Confirm `dictionary_attached` via `inspect` (optional but recommended)
2. Execute `map_lines` to assign reporting lines to postings
3. Run `aggregate` using `mapped_rows` and `store_expanded` to produce `store_totals`
4. Call `publish` to submit the deliverable and finalize the order

## Verification
Check that `store_totals` appears in `available_outputs` after successful aggregation and publication.

## Constraints / Guardrails
- Requires `account_index` to be present in `starting_stock` or available_outputs
- Cannot proceed without `dictionary_attached` (now handled via reuse)
- Processing steps are irreversible once initiated
- Publication ends the order immediately upon submission

## Output
`store_totals` output containing aggregated financial data ready for delivery
