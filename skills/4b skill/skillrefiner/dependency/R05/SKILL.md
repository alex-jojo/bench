---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules
- **Mandatory First Step**: Apply `load_dictionary` to generate `dictionary_attached` (required for `publish`). 
- **Expand Store**: Use `expand_store` to produce `store_expanded` (critical for `map_lines` and `aggregate`). 
- **Map and Aggregate**: Apply `map_lines` to generate `mapped_rows`, then `aggregate` to produce `store_totals` (required for `publish`). 
- **Alternative Path**: If deliverable requires `account_expanded`, apply `expand_account` directly before `publish`. 
- **Terminal Check**: `publish` succeeds only if `dictionary_attached`, `store_expanded`, or `account_expanded` is present.

## Prerequisites
- `load_dictionary` must precede `map_lines` and `aggregate`. 
- `expand_store` is required for `map_lines` to function. 
- `expand_account` is optional but required for deliverables relying on `account_expanded`.

## Acceptance Criteria
- `publish` is accepted if: 
  - `dictionary_attached` is present (via `load_dictionary`), or 
  - `store_expanded` is present (via `expand_store`), or 
  - `account_expanded` is present (via `expand_account`). 

## Tool Failures
- `expand_period` fails if period group is unexposed. 
- `expand_store` fails if store group is unexposed. 
- `index_accounts` fails if account index already exists.

## Key Observations
- **R05/R04**: `load_dictionary` is mandatory for `publish`. 
- **R05/R05**: `load_dictionary → expand_store → map_lines → aggregate → publish` is a valid path. 
- **R05/R01**: `expand_account` alone suffices if deliverable is `account_expanded`. 
- **R05/R18**: `store_expanded` is mandatory for `publish` in some cases. 
- **R05/R15**: `map_lines` fails without `source_rows` (requires `expand_store`). 

