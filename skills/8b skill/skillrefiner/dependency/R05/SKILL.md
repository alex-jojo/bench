---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules

### Starting Stock
- `dictionary_attached` is available if `load_dictionary` is applied.
- `source_rows` requires `account_expanded`, `period_expanded`, and `store_expanded` (R05/R08).
- `store_expanded` is available after `expand_store` (R05/R03/R09).
- `account_expanded` is available after `expand_account` (R05/R01).
- `period_expanded` is available after `expand_period` (R05/R02).

### Successful Operations
1. **For `account_expanded`/`period_expanded`/`store_expanded` deliverables**: Apply `expand_*` tool directly (R05/R01/R02/R03). No further steps required if publication accepts these outputs.
2. **For `mapped_rows`**: 
   - Apply `load_dictionary` (R05/R05/R07/R10) to produce `dictionary_attached`.
   - Apply `expand_store` (R05/R05/R09) to generate `store_expanded` and `source_rows`.
   - Apply `map_lines` (R05/R05/R06/R09/R10) using `dictionary_attached` and `source_rows`.
3. **For `store_totals`**: 
   - Apply `load_dictionary` (R05/R07/R10) to produce `dictionary_attached`.
   - Apply `map_lines` (R05/R07/R10) to generate `mapped_rows`.
   - Apply `aggregate` (R05/R07) to produce `store_totals`.

### Rejected Operations
- `expand_period` requires `account_expanded` or `store_expanded` (R05/R11).
- `map_lines` requires `dictionary_attached` and `source_rows` (R05/R16).
- `aggregate` cannot produce `mapped_rows` (R05/R17).
- `expand_store` requires prior `expand_account`/`expand_period` (R05/R13).

### Terminal Acceptance
- **Publication succeeds** only if:
  - `dictionary_attached` is present (R05/R19).
  - `store_expanded` is present for deliverables requiring it (R05/R03/R18).
  - `mapped_rows` or `store_totals` are present (R05/R05/R07).

### Exceptions
- `expand_account`/`expand_period` may be optional if deliverable doesn't require their outputs (R05/R02).
- `source_rows` is prerequisite for `index_accounts` (R05/R09).

