---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules
- If dictionary_attached is not in starting_stock, apply load_dictionary.
- Apply index_accounts to generate account_index.
- Apply map_lines to generate mapped_rows.
- Expand account, store, and period groups in sequence (expand_account → expand_store → expand_period) to produce period_expanded.
- Publish when all required outputs (account_expanded, store_expanded, period_expanded, mapped_rows) are present.

## Acceptance Criteria
- Required outputs: account_expanded, store_expanded, period_expanded, mapped_rows.
- Terminal acceptance: publish is accepted only when all required outputs are present.

## Rejected Operations
- expand_store is rejected if it causes candidate_void (e.g., R11/R11).
- index_accounts is rejected if dictionary_attached is missing (e.g., R11/R12).
- map_lines is rejected if source_rows are missing (e.g., R11/R15).

## Starting Stock
- Includes supplier's batch and any pre-existing outputs (e.g., base_worksheet).

## Success Conditions
- All required outputs are materialized in the correct order.
- No irreversible failures (e.g., load_dictionary applied when dictionary_attached is already present).

## Key Observations
- R11/R03: expand_account → expand_store → expand_period → publish (successful sequence).
- R11/R11: expand_store causes candidate_void (rejected operation).
- R11/R12: index_accounts requires dictionary_attached (prerequisite).
- R11/R14: load_dictionary voids candidate when dictionary_attached is already present.
- R11/R15: map_lines requires source_rows (prerequisite).
- R11/R18: period_expanded is required for publication (terminal acceptance).
