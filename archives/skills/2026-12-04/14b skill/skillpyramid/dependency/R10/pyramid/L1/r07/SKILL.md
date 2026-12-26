---
name: dependency-r10-r07
description: |
  Provisional Skill: Store Close Schedule Processing
---

# Store Close Schedule Processing

## Purpose
Deliver `store_totals` for period/store/reporting line totals by reusing account indexing, mapping lines, and aggregation.

## When to Use
When starting stock includes `source_rows`, expanded groups (`account_expanded`, `period_expanded`, `store_expanded`), and `dictionary_attached`, and the goal is to generate `store_totals`.

## Inputs / Expected Context
- `source_rows` (from `expand_account`)
- `dictionary_attached` (from `load_dictionary`)
- Expanded groups (`account_expanded`, `period_expanded`, `store_expanded`)

## Workflow
1. [reuse skill: index-accounts-for-account-index | when: account index needed | provides: account_index]
2. Apply `map_lines` to generate `mapped_rows`
3. Apply `aggregate` to produce `store_totals`
4. Publish once `store_totals` is available

## Verification
Confirm `account_index` exists in `available_outputs` after step 1, then verify `mapped_rows` and `store_totals` are generated sequentially.

## Constraints / Guardrails
- Requires `source_rows` and `dictionary_attached` before reusing `index-accounts-for-account-index`
- Fails if prerequisites are missing (e.g., `dictionary_attached` not attached or `source_rows` not expanded)
- Must follow sequence: index → map → aggregate → publish

## Output
`store_totals` (aggregated period/store/reporting line totals)
