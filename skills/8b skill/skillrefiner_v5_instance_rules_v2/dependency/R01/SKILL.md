---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules

### Starting Stock
- `dictionary` must be present in starting_stock for `load_dictionary` to succeed.
- `source_rows` must be present in starting_stock for `map_lines` to succeed.

### Successful Operations
1. **`load_dictionary`** must precede `map_lines` or `aggregate`:
   - Produces `dictionary_attached` (required for mapping/aggregation).
   - Fails if dictionary not in starting_stock (e.g., R01/R12).

2. **Single-group expansion** for direct deliverables:
   - `expand_period` → `period_expanded` (sufficient for publication, R01/R01).
   - `expand_store` → `store_expanded` (sufficient for publication, R01/R02).
   - `expand_account` → `account_expanded` (sufficient for publication, R01/R03).

3. **Multi-step requirements**:
   - `account_index` requires `expand_account` → `index_accounts` (R01/R09).
   - `mapped_rows` requires `load_dictionary` → `expand_account` → `map_lines` (R01/R05).
   - `store_totals` requires `load_dictionary` → `map_lines` → `aggregate` (R01/R07).

### Rejected Operations
1. **Missing prerequisites** void candidates:
   - `expand_store`/`expand_account` fail without prior `account_expanded`/`period_expanded` (R01/R11, R01/R13).
   - `map_lines` fails without `dictionary_attached`/`source_rows` (R01/R16, R01/R17).
   - Reapplying operations (e.g., `index_accounts`) voids candidates (R01/R14).

2. **Unresolved dependencies**:
   - `account_expanded` is mandatory for publication (R01/R18).
   - `source_rows` may be implicit in some workflows (R01/R20).

### Terminal Acceptance
- **Publication** requires:
  - Target deliverable (`period_expanded`, `store_expanded`, `account_expanded`, `mapped_rows`, `store_totals`, or `dictionary_attached`) to be present.
  - No voided candidates (e.g., R01/R04, R01/R07).

### Exceptions
- Single-group expansions may bypass other expansions (e.g., `expand_store` alone works, R01/R02).
- `load_dictionary` is mandatory for all mapping/aggregation paths (R01/R12, R01/R16).

