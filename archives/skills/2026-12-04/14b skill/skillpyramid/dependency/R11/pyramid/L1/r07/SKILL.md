---
name: dependency-r11-r07
description: |
  Index-Accounts-Then-Map-Then-Aggregate for Store Totals (with reuse)
---

# Index-Accounts-Then-Map-Then-Aggregate for Store Totals

## Purpose
Produce `store_totals` by reusing the `apply-index-accounts-tool` skill to generate `account_index`, then mapping and aggregating.

## When to Use
When the deliverable is `store_totals` and `starting_stock` includes `source_rows`, `dictionary_attached`, and expanded groups (`account_expanded`, `period_expanded`, `store_expanded`).

## Inputs / Expected Context
- `source_rows` (supplier batch data)
- `dictionary_attached` (account dictionary file)
- Expanded groups (`account_expanded`, `period_expanded`, `store_expanded`)
- No prior `account_index`, `mapped_rows`, or `store_totals`

## Workflow
1. [reuse skill: apply-index-accounts-tool | when: account_index needed | provides: account_index]
2. Apply `map_lines` to generate `mapped_rows`
3. Apply `aggregate` to produce `store_totals`
4. Call `publish` when `store_totals` is available

## Verification
- Confirm `account_index` is generated via reuse of `apply-index-accounts-tool`
- Check that `mapped_rows` and `store_totals` appear in available outputs
- Validate `publish` succeeds with `store_totals` present

## Constraints / Guardrails
- Requires `dictionary_attached` in starting_stock
- Fails if applied without `source_rows` or expanded groups
- Cannot reuse if `account_index` already exists in worksheet

## Output
`store_totals` (aggregated store data with account mappings)
