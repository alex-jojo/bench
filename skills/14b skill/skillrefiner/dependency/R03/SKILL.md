---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Starting Stock
- **base_worksheet** is always present.
- **dictionary_attached** and **account_index** may be present if loaded/indexed in prior steps.
- **source_rows**, **mapped_rows**, or **store_totals** are absent unless explicitly generated.

## Successful Operations
### Deliverable: store_expanded
- **Action**: `expand_store`
- **Prerequisite**: None (directly produces store_expanded)
- **Output**: store_expanded
- **Trace**: R03/R01 (succeeded with 1 call)

### Deliverable: account_expanded
- **Action**: `expand_account`
- **Prerequisite**: dictionary_attached (via load_dictionary or starting_stock)
- **Output**: account_expanded
- **Trace**: R03/R02 (succeeded with 3 calls)

### Deliverable: period_expanded
- **Action**: `expand_period`
- **Prerequisite**: None (directly produces period_expanded)
- **Output**: period_expanded
- **Trace**: R03/R03 (succeeded with 3 calls)

### Deliverable: source_rows
- **Action**: `expand_store`, `expand_account`, `expand_period`
- **Prerequisite**: All three expansions must be completed
- **Output**: source_rows
- **Trace**: R03/R08 (succeeded with 3 expansions)

### Deliverable: mapped_rows
- **Action**: `map_lines`
- **Prerequisite**: source_rows AND account_index
- **Output**: mapped_rows
- **Trace**: R03/R05 (succeeded with 3 calls)

### Deliverable: store_totals
- **Action**: `aggregate`
- **Prerequisite**: mapped_rows
- **Output**: store_totals
- **Trace**: R03/R07 (succeeded with 3 calls)

## Rejected Operations
### Invalid Prerequisite
- **Action**: `expand_account` when dictionary_attached is absent
- **Outcome**: Candidate void (R03/R11)
- **Trace**: R03/R11 (failed despite load_dictionary and index_accounts)

### Redundant Expansion
- **Action**: `expand_store` when store_expanded is in starting_stock
- **Outcome**: Candidate void (R03/R07)
- **Trace**: R03/R07 (existing output voids candidate)

### Missing Prerequisite
- **Action**: `map_lines` without source_rows
- **Outcome**: Candidate void (R03/R15)
- **Trace**: R03/R15 (source_rows missing caused failure)

## Terminal Acceptance
### Publication Requirements
- **Deliverable**: store_expanded → publish after expand_store
- **Deliverable**: source_rows → publish after all three expansions
- **Deliverable**: store_totals → publish after aggregate
- **Trace**: R03/R01 (store_expanded → publish succeeded)

### Mandatory Sequences
- **index_accounts** requires dictionary_attached (R03/R04, R03/R06)
- **map_lines** requires source_rows AND account_index (R03/R05, R03/R16)
- **aggregate** requires mapped_rows (R03/R17)

## Prerequisite Dependencies
### Expansion Dependencies
- **source_rows** requires expand_store, expand_account, expand_period (R03/R08)
- **map_lines** requires expand_period (to unlock source_rows) AND index_accounts (R03/R05)

### Tool Skipping Rules
- Skip `load_dictionary` if dictionary_attached is in starting_stock (R03/R06)
- Skip expansions if their outputs are already in starting_stock (R03/R07)

### Unresolved Dependencies
- **expand_account** requires untested prerequisites beyond dictionary_attached and account_index (R03/R11)
- **expand_period** may require untested prerequisites (R03/R13)
