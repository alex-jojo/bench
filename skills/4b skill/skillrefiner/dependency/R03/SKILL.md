---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules
- **expand_store** must be applied first before any account or period expansion steps (R03/R01, R03/R02, R03/R03, R03/R08).
- **load_dictionary** is required for dictionary_attached target. Cannot be reapplied once dictionary_attached is present (R03/R14).
- **index_accounts** must be applied after dictionary_attached is available for account_index (R03/R04, R03/R05, R03/R07).
- **map_lines** requires account_index (produced by index_accounts) and source_rows (R03/R05, R03/R16).
- **aggregate** is required for store_totals, which depends on mapped_rows (R03/R07, R03/R08).
- **expand_period** is mandatory for period_expanded (R03/R13, R03/R18), which is required for publication (R03/R18).
- **account_index** must be generated before publication (R03/R19, R03/R20).
- **source_rows** must be present in available_outputs for deliverable acceptance (R03/R20).

## Key Observations
- R03/R11: expand_account failed due to unexposed account group (R03/R11).
- R03/R14: load_dictionary cannot be reapplied after dictionary_attached (R03/R14).
- R03/R16: map_lines failed without account_index (R03/R16).
- R03/R18: period_expanded required for publication (R03/R18).
- R03/R19: account_index missing for publication (R03/R19).

## Accepted Outputs
- **dictionary_attached**: produced by load_dictionary (R03/R09).
- **account_index**: produced by index_accounts (R03/R04, R03/R07).
- **mapped_rows**: produced by map_lines (R03/R05, R03/R06).
- **store_totals**: produced by aggregate (R03/R07, R03/R08).
- **period_expanded**: produced by expand_period (R03/R03, R03/R13).
- **source_rows**: required for publication (R03/R20).

## Conflicts Resolved
- expand_store must precede account/period expansions (R03/R02, R03/R03).
- load_dictionary is single-use (R03/R14).
- map_lines requires account_index (R03/R16).
- period_expanded is mandatory for publication (R03/R18).

## Confidence
0.95