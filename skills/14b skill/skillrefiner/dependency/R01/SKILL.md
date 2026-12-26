---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules
### Deliverable-specific prerequisites
- **period_expanded** requires `expand_period` first (R01/R01). Skip if already in starting_stock (R01/R07).
- **store_expanded** requires `expand_store` first (R01/R02). Skip if already in starting_stock (R01/R07).
- **account_expanded** requires `expand_account` first (R01/R03, R01/R08). Skip if already in starting_stock (R01/R07).
- **source_rows** requires `expand_account` to generate them (R01/R05, R01/R15). Skip if already in starting_stock.
- **account_index** requires `index_accounts` after `expand_account` (R01/R09). Skip if already in starting_stock.

### Tool dependencies
- `load_dictionary` must precede `map_lines` if `dictionary_attached` is required (R01/R05, R01/R06). Skip if `dictionary_attached` is already in starting_stock.
- `map_lines` requires `source_rows` (R01/R15). `aggregate` requires `mapped_rows` (R01/R17).
- `index_accounts` must be performed before `load_dictionary` (R01/R12). Skip if `account_index` is already in starting_stock (R01/R14).

### Rejection conditions
- Reapplying `index_accounts` when `account_index` is already present voids the candidate (R01/R14).
- Attempting `map_lines` without `source_rows` or `aggregate` without `mapped_rows` voids the candidate (R01/R15, R01/R17).
- `load_dictionary` without `account_index` voids the candidate (R01/R12).

### Terminal acceptance
- Publication succeeds only when all required outputs are present and no prerequisites are missing (R01/R01, R01/R02, R01/R04).
- `dictionary_attached` is required for publication unless explicitly excluded (R01/R19).
- `expand_account` must succeed to generate `source_rows` if not in starting_stock (R01/R15).