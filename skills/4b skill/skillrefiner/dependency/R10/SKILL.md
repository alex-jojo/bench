---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules
- **Load dictionary**: Apply `load_dictionary` if `dictionary_attached` is not in starting stock. (R10/R09)
- **Index accounts**: Apply `index_accounts` only if `dictionary_attached` is present and `account_expanded` is not already available. (R10/R12)
- **Expand store/period**: Apply `expand_store`/`expand_period` only if `store_expanded`/`period_expanded` are not in starting stock. (R10/R05)
- **Expand account**: Apply `expand_account` to produce `account_expanded` if not already present. (R10/R18)
- **Map lines**: Apply `map_lines` only if `account_index` is available and `source_rows` is required as output. (R10/R20)
- **Aggregate**: Apply `aggregate` only if `mapped_rows` is available and `store_totals` is required. (R10/R07)
- **Publish**: Only publish when `account_expanded` (R10/R18) and `store_totals` (R10/R07) are present, and no `candidate_void` occurred.

## Exceptions
- Skip `expand_store`/`expand_period` if `store_expanded`/`period_expanded` are in starting stock. (R10/R05)
- Skip `index_accounts` if `account_index` is already available. (R10/R06)
- Skip `map_lines` if `source_rows` is required as output. (R10/R20)
- Skip `aggregate` if `store_totals` is not required. (R10/R01)

## Key Observations
- R10/R11: `expand_period` caused `candidate_void` in specific contexts.
- R10/R12: `index_accounts` failed without `account_expanded`.
- R10/R18: `account_expanded` is strictly required for publication.
- R10/R20: `map_lines` invalidates `source_rows` if applied.

## Confidence
0.95