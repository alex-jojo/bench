---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules
- **If target is `store_expanded`**: Only call `expand_store` (R10/R01). No grouping expansions or mappings required.
- **If target is `period_expanded`**: Only call `expand_period` (R10/R02). No grouping expansions or mappings required.
- **If target is `account_expanded`**: Only call `expand_account` (R10/R03). No grouping expansions or mappings required.
- **If target requires `source_rows`**: Sequentially call `expand_store`, `expand_period`, and `expand_account` in any order (R10/R08). No aggregation or mapping required.
- **If target is `mapped_rows`**: Call `index_accounts` → `map_lines` (R10/R05/R06). Load `dictionary_attached` only if not in starting_stock (R10/R09).
- **If target is `store_totals`**: Call `index_accounts` → `map_lines` → `aggregate` (R10/R07). No grouping expansions required.
- **If `dictionary_attached` is missing from starting_stock**: Call `load_dictionary` before `index_accounts` (R10/R12/R13).
- **If `account_expanded` is present but `account_index` is required**: Call `index_accounts` after `expand_account` (R10/R19).
- **If `expand_period` is called**: Requires `store_expanded` as prerequisite (R10/R11).
- **If `expand_account` is called**: Requires `account_index` as prerequisite (R10/R13).
- **Publish only when**: `store_expanded`, `period_expanded`, `account_expanded`, `mapped_rows`, or `store_totals` is available (R10/R04/R05/R07).

## Prerequisites
- `map_lines` requires `account_index` and `source_rows` (R10/R16/R15).
- `aggregate` requires `mapped_rows` (R10/R17).
- `index_accounts` requires `dictionary_attached` or `load_dictionary` (R10/R04/R06).
- `expand_account` requires `account_index` (R10/R13).
- `expand_period` requires `store_expanded` (R10/R11).

## Terminal acceptance
- **Success**: Deliverable matches target output (e.g., `store_expanded`, `mapped_rows`, `store_totals`).
- **Failure**: Missing required outputs (e.g., `account_index`, `mapped_rows`) or unmet prerequisites (e.g., `expand_period` without `store_expanded`).

## Key observations
- "R10/R01": `expand_store` alone suffices for `store_expanded` (no grouping needed).
- "R10/R08": `source_rows` requires all three expansions (store/period/account) in any order.
- "R10/R11": `expand_period` fails without `store_expanded`.
- "R10/R13": `expand_account` fails without `account_index`.
- "R10/R19": `account_expanded` alone cannot publish; `account_index` is mandatory.
- "R10/R06": `load_dictionary` is optional if `dictionary_attached` is in starting_stock.
- "R10/R16": `map_lines` fails without `account_index`.

Confidence: 0.95