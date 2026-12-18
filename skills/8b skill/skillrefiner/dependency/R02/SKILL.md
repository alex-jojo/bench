---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules

### Direct Expansion for Publication
If the outermost group (period, store, or account) is exposed:
- Use `expand_period` → produces `period_expanded` for publication (R02/R01, R02/R02)
- Use `expand_store` → produces `store_expanded` for publication (R02/R02)
- Use `expand_account` → produces `account_expanded` for publication (R02/R03)

### Indexing with Dictionary
If `dictionary_attached` is in starting_stock:
- Use `index_accounts` → produces `account_index` for publication (R02/R04, R02/R09)

### Store Totals Pipeline
For `store_totals` deliverable:
1. `index_accounts` (requires `dictionary_attached`)
2. `map_lines` (requires `source_rows`)
3. `aggregate` (requires `mapped_rows`)

### Mandatory Prerequisites
- `expand_store` requires `account_expanded`/`period_expanded` (R02/R11)
- `map_lines` requires `source_rows` (R02/R15, R02/R16)
- `aggregate` requires `mapped_rows` (R02/R17)

### Terminal Acceptance
- Publish only when:
  - `period_expanded`/`store_expanded`/`account_expanded` are present (R02/R01-R03)
  - `account_index` is present (R02/R04)
  - `store_totals` is produced via `aggregate` (R02/R07)

### Rejected Operations
- `expand_account` without `dictionary_attached`/`index_accounts` (R02/R13, R02/R18)
- `map_lines` without `source_rows` (R02/R15, R02/R16)
- `aggregate` without `mapped_rows` (R02/R17)

### Unresolved Cases
- `source_rows` generation mechanism (R02/R20)
- `expand_store` without prior expansions (R02/R11)
