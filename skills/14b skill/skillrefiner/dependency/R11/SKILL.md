---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from supplied work-order histories. Follow the public task/tool interface for the current work order.

## Rules
### Starting Stock Requirements
- **dictionary_attached** must be present in starting_stock or loaded via `load_dictionary` before `index_accounts` (R11/R12, R11/R14).
- **base_worksheet** is always assumed present in starting_stock.

### Target-Specific Processing Chains
#### For `account_expanded` (Account Handoff)
- **Path**: `expand_account` (1 call)
- **Prerequisites**: None
- **Acceptance**: Publication succeeds if `account_expanded` is available (R11/R01).

#### For `store_expanded` (Store Handoff)
- **Path**: `expand_account` → `expand_store` (2 calls)
- **Prerequisites**: None
- **Acceptance**: Publication succeeds if `store_expanded` is available (R11/R02).

#### For `period_expanded` (Period Handoff)
- **Path**: `expand_period` (1 call)
- **Prerequisites**: None
- **Acceptance**: Publication succeeds if `period_expanded` is available (R11/R03).

#### For `mapped_rows` (Mapping Deliverable)
- **Path**: `index_accounts` → `expand_period` → `map_lines` (3 calls)
- **Prerequisites**:
  - `dictionary_attached` (loaded via `load_dictionary` if missing)
  - `base_worksheet`
- **Acceptance**: Publication succeeds if `mapped_rows` is available (R11/R05).

#### For `store_totals` (Aggregation Deliverable)
- **Path**: `index_accounts` → `map_lines` → `aggregate` (3 calls)
- **Prerequisites**:
  - `dictionary_attached` (loaded via `load_dictionary` if missing)
  - `base_worksheet`
- **Acceptance**: Publication succeeds if `store_totals` is available (R11/R07).

### Mandatory Prerequisites
- **`load_dictionary`** must precede `index_accounts` if `dictionary_attached` is missing (R11/R12, R11/R14).
- **`index_accounts`** requires `dictionary_attached` and `base_worksheet` (R11/R04, R11/R06).
- **`map_lines`** requires `source_rows` (R11/R15) and `account_index` (R11/R16).
- **`aggregate`** requires `mapped_rows` (R11/R17).
- **`expand_store`** requires `mapped_rows` (R11/R11).
- **`expand_period`** requires `mapped_rows` (R11/R13).

### Rejected Operations
- **`expand_store`** fails without `mapped_rows` (R11/R11).
- **`index_accounts`** fails without `dictionary_attached` (R11/R12).
- **`load_dictionary`** fails if `dictionary_attached` is already present (R11/R14).
- **`map_lines`** fails without `source_rows` or `account_index` (R11/R15, R11/R16).
- **`aggregate`** fails without `mapped_rows` (R11/R17).
- **`publish`** fails without `period_expanded` and `account_index` (R11/R18, R11/R19).

### Terminal Acceptance Conditions
- Publication succeeds only when the required deliverable (e.g., `store_expanded`, `mapped_rows`, `store_totals`) is present in available_outputs and all prerequisites are met.
- Work order voids if any operation is applied with unmet prerequisites or redundantly (e.g., `load_dictionary` when `dictionary_attached` exists).
