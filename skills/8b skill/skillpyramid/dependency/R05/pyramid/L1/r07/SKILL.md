---
name: dependency-r05-r07
description: |
  Sequential processing for store totals using reusable dictionary attachment
---

# Sequential Processing for Store Totals

## Purpose
Produce store totals by sequentially applying mapping, aggregation, and publication after attaching the account dictionary.

## When to Use
When the worksheet requires `store_totals` via the dependency chain: `load_dictionary` → `map_lines` → `aggregate` → `publish`, given `source_rows`, `account_expanded`, `period_expanded`, and `store_expanded` in starting_stock.

## Inputs / Expected Context
- `base_worksheet` from starting_stock
- `source_rows` from starting_stock
- `account_expanded`, `period_expanded`, `store_expanded` from starting_stock

## Workflow
1. [reuse skill: load-dictionary | when: dictionary_attached is needed | provides: dictionary_attached]
2. Call `map_lines` to produce `mapped_rows` (requires `dictionary_attached`)
3. Call `aggregate` to produce `store_totals` (requires `mapped_rows`)
4. Call `publish` to finalize `store_totals` (requires `store_totals` in `available_outputs`)

## Verification
Confirm `dictionary_attached` appears in `available_outputs` after step 1. Validate `mapped_rows` and `store_totals` in subsequent steps. Ensure `publish` succeeds with `store_totals` in `available_outputs`.

## Constraints / Guardrails
- Mandatory prerequisite: `load_dictionary` must succeed before `map_lines`
- Single-use operations: `map_lines`, `aggregate`, and `publish` cannot be reapplied
- Work unit limit: Max 4 calls (as in original trajectory R07)
- Failure mode: Any step failure voids the candidate

## Output
`store_totals` - Aggregated totals per store after dictionary attachment, mapping, and aggregation
