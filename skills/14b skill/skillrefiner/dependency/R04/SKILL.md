---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Starting Stock Requirements
- **account_index**: If present, skip `index_accounts`.
- **dictionary_attached**: If present, skip `load_dictionary`.
- **source_rows**: If present, skip `expand_period`.
- **store_expanded**: If present, skip `expand_store`.
- **period_expanded**: If present, skip `expand_period`.

## Successful Operations
### 1. Expand Period for Source Rows
- **Prerequisite**: Exposed period group and `source_rows` not in starting_stock.
- **Action**: `expand_period` → produces `period_expanded` and `source_rows`.
- **Evidence**: R04/R09 (source_rows required for index_accounts), R04/R18 (period_expanded mandatory for deliverables).

### 2. Index Accounts
- **Prerequisite**: `source_rows` available (via `expand_period`) and `account_index` not in starting_stock.
- **Action**: `index_accounts` → produces `account_index`.
- **Evidence**: R04/R09 (index_accounts depends on source_rows), R04/R14 (duplicate account_index voids candidate).

### 3. Load Dictionary
- **Prerequisite**: `account_index` available (via `index_accounts` or starting_stock).
- **Action**: `load_dictionary` → produces `dictionary_attached`.
- **Evidence**: R04/R12 (dictionary_attached required for publication), R04/R19 (missing dictionary_attached rejects publication).

### 4. Map Lines
- **Prerequisite**: `source_rows` and `dictionary_attached` available.
- **Action**: `map_lines` → produces `mapped_rows`.
- **Evidence**: R04/R05 (map_lines requires source_rows and dictionary_attached), R04/R17 (missing mapped_rows voids aggregate).

### 5. Aggregate
- **Prerequisite**: `mapped_rows` available.
- **Action**: `aggregate` → produces `store_totals`.
- **Evidence**: R04/R07 (aggregate depends on mapped_rows), R04/R17 (aggregate fails without mapped_rows).

## Rejected Operations
- **index_accounts**: Fails if `account_index` already exists in starting_stock (R04/R14).
- **load_dictionary**: Fails if `account_index` is missing (R04/R12).
- **expand_account**: Fails if `account_index` is missing (R04/R11).
- **map_lines**: Fails if `source_rows` or `dictionary_attached` are missing (R04/R15).
- **aggregate**: Fails if `mapped_rows` is missing (R04/R17).

## Terminal Acceptance
- **Publication**: Requires:
  - `dictionary_attached` (R04/R19).
  - `period_expanded` if deliverable requires it (R04/R18).
  - `store_totals` if deliverable requires it (R04/R01).
  - `mapped_rows` if deliverable requires it (R04/R05).
- **Evidence**: R04/R03 (publication succeeds with period_expanded), R04/R04 (publication succeeds with dictionary_attached).

## Unresolved Dependencies
- **Alternative paths for source_rows**: No evidence confirms whether `source_rows` can be obtained without `expand_period` (R04/R06 vs. R04/R15).
- **expand_account vs. expand_store independence**: Confirmed by R04/R02 (account_expanded suffices for deliverables), but R04/R01 shows store_expanded may be required for some deliverables.
