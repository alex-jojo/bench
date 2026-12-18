---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules
- **If target is store_expanded/account_expanded/period_expanded**, apply expand_store/expand_account/expand_period respectively. These tools directly produce the required output without needing intermediate processing (confirmed by R04/R01, R04/R02, R04/R03, R04/R08).
- **If deliverable requires aggregation (store_totals)**, execute: load_dictionary → index_accounts → map_lines → aggregate. Load_dictionary is prerequisite for map_lines (R04/R05, R04/R06, R04/R07). Map_lines requires dictionary_attached and period_expanded (conditional, per R04/R05) or source_rows (R04/R16).
- **expand_period** requires dictionary_attached or mapped_rows in available_outputs (R04/R13). Check prerequisites before applying.
- **map_lines** requires source_rows, account_index, and dictionary_attached (R04/R12, R04/R15). Ensure all are present before execution.
- **publish** requires dictionary_attached (R04/R19) and all deliverable outputs. Verify target is met before finalizing.
- **Avoid redundant operations**: If store_expanded/account_expanded is in starting_stock, skip expansion steps (R04/R04).
- **Handle missing prerequisites**: If expand_account fails (R04/R11), ensure source_rows is generated via map_lines or expansion. If load_dictionary fails (R04/R12), confirm account_index and source_rows are present.

## Acceptance requirements
- **Terminal acceptance**: Publish only when target output matches deliverable (e.g., store_expanded for account_expanded targets, store_totals for aggregation). Reject if any prerequisite is missing (R04/R14, R04/R17).
- **Successful operations**: Expand_store/expand_account/expand_period succeed if target matches output (R04/R01, R04/R02, R04/R03). Load_dictionary succeeds only if no prior dictionary_attached exists (R04/R04).
- **Rejected operations**: expand_period fails without dictionary_attached/mapped_rows (R04/R13). map_lines fails without source_rows (R04/R15). Aggregate fails without mapped_rows (R04/R17).

## Unresolved conditions
- Period_expanded may or may not be required for mapping (R04/R05 vs. R04/R07). Dependent on mapping configuration.
- Expand_store/expand_account/expand_period may be redundant if outputs are in starting_stock (R04/R04).

