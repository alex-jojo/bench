---
name: expand-groups-for-source-rows
description: |
  Expand account, period, and store groups to unlock source rows for publication, requiring dictionary attachment as a prerequisite
---

# Expand Groups for Source Rows Publication

## Purpose
Expand account, period, and store groups to unlock source rows for publication, requiring dictionary attachment as a prerequisite.

## When to Use
When `dictionary_attached` is required to access source rows, and the worksheet contains `base_worksheet` and `account_index` from starting_stock.

## Inputs / Expected Context
- `base_worksheet` from starting_stock
- `account_index` from starting_stock
- `dictionary_attached` from starting_stock or via `load-dictionary` execution

## Workflow
1. [reuse skill: load-dictionary | when: dictionary needed | provides: dictionary attached]
2. Expand account group to produce `account_expanded`
3. Expand period group to produce `period_expanded`
4. Expand store group to produce `store_expanded`
5. Publish `source_rows` directly without mapping or aggregation

## Verification
Confirm `dictionary_attached` is in `available_outputs` before expansions. Validate `source_rows` is accessible via expanded groups and successfully published.

## Constraints / Guardrails
- Single-use: Cannot reapply `load_dictionary` if already performed
- Mandatory prerequisite: Requires `dictionary_attached` before group expansions
- Minimal calls: 5 total (1 for dictionary + 4 for expansions/publish)

## Output
`source_rows` - Published source data structure from expanded groups
