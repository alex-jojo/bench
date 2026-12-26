---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Starting Stock Requirements
- **Supplier Batch**: Available in worksheet before first action
- **Initial Outputs**: Only `base_worksheet` is guaranteed; all other outputs (e.g., `dictionary_attached`, `source_rows`) must be generated via tool calls

## Successful Operations
### Expansion Requirements
- **period_expanded**: Requires `expand_period` (no account/store expansions needed)
- **store_expanded**: Requires `expand_store` (period expansion optional)
- **account_expanded**: Requires `expand_account` (dictionary_attached must be present)

### Prerequisite Chains
1. **Dictionary Attachment**:
   - `load_dictionary` must be called if `dictionary_attached` is missing
   - `index_accounts` requires `dictionary_attached` (R02/R12 failure proof)

2. **Account Indexing**:
   - `index_accounts` → produces `account_index`
   - Required for `map_lines` and `aggregate`

3. **Line Mapping**:
   - `map_lines` requires `account_index` (R02/R15 failure proof)
   - Produces `mapped_rows` (required for publication)

4. **Aggregation**:
   - `aggregate` requires `mapped_rows` (R02/R17 failure proof)
   - Produces `store_totals`

## Rejected Operations
### Invalid Prerequisites
- `index_accounts` without `dictionary_attached` → voids candidate (R02/R12)
- `expand_store` without `mapped_rows` or `store_totals` → voids candidate (R02/R11)
- `map_lines` without `account_index` → voids candidate (R02/R15, R02/R16)
- `aggregate` without `mapped_rows` → voids candidate (R02/R17)

### Skipped Required Expansions
- **account_expanded** deliverable without `expand_account` → publication fails (R02/R19)
- **store_expanded** deliverable without `expand_store` → publication fails (R02/R02)

## Terminal Acceptance
### Publication Requirements
- **account_index** must be present for `account_expanded` deliverables (R02/R19)
- **mapped_rows** must be present for `map_lines` deliverables (R02/R10)
- **store_totals** must be present for `aggregate` deliverables (R02/R07)
- **dictionary_attached** must be present for dictionary deliverables (R02/R09)

### Valid Paths
1. `expand_period` → `publish` (R02/R01)
2. `load_dictionary` → `index_accounts` → `map_lines` → `publish` (R02/R06)
3. `expand_store` → `index_accounts` → `expand_account` → `map_lines` → `publish` (R02/R10)

### Unresolved Conditions
- Whether `expand_account` is required before `index_accounts` when `source_rows` are missing (R02/R10 vs R02/R07)
- Whether `source_rows` alone can satisfy publication (R02/R20)
