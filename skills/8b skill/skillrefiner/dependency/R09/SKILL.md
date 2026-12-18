---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules
- **If** required_output is `store_expanded`: Perform `expand_store` directly before publication. No prerequisites needed for this deliverable.
- **If** required_output is `period_expanded`: Perform `expand_period` directly before publication. No prerequisites needed for this deliverable.
- **If** required_output is `account_expanded`: Perform `expand_account` **after** `expand_store` and `expand_period` in sequence. Skipping any step prevents output availability.
- **If** required_output is `mapped_rows`: Perform `map_lines` **after** `load_dictionary` and `expand_account` (which provides `source_rows`). `load_dictionary` is mandatory for mapping.
- **If** required_output is `store_totals`: Perform `aggregate` **after** `map_lines` (which requires `load_dictionary` and `source_rows`). No expansions needed if `mapped_rows` alone meets the deliverable.
- **If** required_output is `dictionary_attached`: Perform `load_dictionary` before any mapping or publication. Failure to attach the dictionary voids the candidate (e.g., R09/R19).
- **If** publication is requested: Ensure `dictionary_attached` is present and the required_output is in available_outputs. Missing prerequisites like `account_expanded` (R09/R18) or `mapped_rows` (R09/R17) cause terminal rejection.
- **If** `expand_account` is used: It produces `source_rows` required for `map_lines` (R09/R16). Skipping it without prior expansions voids `map_lines`.
- **If** `index_accounts` is used: Requires `expand_account` (R09/R09). Pre-existing `account_index` in starting_stock may bypass this step (R09/R14).
- **If** `aggregate` is used: Requires `mapped_rows` as a prerequisite (R09/R17). Redundant aggregations may invalidate the candidate (R09/R20).

## Acceptance requirements
- **Terminal acceptance** occurs only when: (1) Required_output is in available_outputs, (2) `dictionary_attached` is present, and (3) no prerequisites are missing (e.g., `account_expanded` for publication).
- **Rejected operations** include: (1) `expand_period` without `store_expanded` (R09/R11), (2) `map_lines` without `source_rows` (R09/R15), (3) `aggregate` without `mapped_rows` (R09/R17).
- **Starting stock** includes: `supplier_batch`, `dictionary_attached` (if supplied), and any pre-existing outputs like `account_index` (R09/R14).

## Key observations
- `account_expanded` is mandatory for publication (R09/R18). Skipping it voids the candidate.
- `dictionary_attached` is required before publication (R09/R19). Loading it after other steps (e.g., R09/R04) is valid.
- `map_lines` requires `source_rows` (from `expand_account`) and `load_dictionary` (R09/R16).
- `aggregate` needs `mapped_rows` (R09/R17). It can produce `store_totals` without expansions (R09/R07).
- `expand_store` can produce `store_expanded` directly (R09/R01), but some workflows require sequential expansions (R09/R03).

