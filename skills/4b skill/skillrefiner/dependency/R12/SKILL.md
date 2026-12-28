---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules
- **Publication requires specific outputs**: If the target is `account_expanded`, `store_expanded`, `period_expanded`, or `source_rows`, expand the corresponding group (e.g., `expand_account` for `account_expanded`). Other expansions (e.g., `expand_account` in R12/R02) are optional but not required for terminal acceptance.
- **Dictionary attachment is mandatory for `dictionary_attached`**: Use `load_dictionary` to produce `dictionary_attached` when the target is this output. Skipping it voids the candidate.
- **`map_lines` is required for `mapped_rows`**: Apply `map_lines` after `load_dictionary` to generate `mapped_rows`. No alternative paths exist in successful traces.
- **`store_totals` depends on `mapped_rows`**: Use `aggregate` only after `map_lines` to produce `store_totals`. Missing `mapped_rows` voids the candidate.
- **Invalid sequences void the candidate**: Sequences like `expand_account` followed by `index_accounts` or `expand_store` for `store_expanded` are invalid and void the candidate.

## Acceptance Criteria
- **Terminal acceptance**: Publication is allowed only when the required output (e.g., `account_expanded`, `dictionary_attached`, `store_totals`) is present in `available_outputs`.
- **Rejected operations**: Any tool application that voids the candidate (e.g., `expand_store` in R12/R11, `index_accounts` in R12/R14) ends the order immediately.

## Exceptions
- **Optional tools**: Tools like `expand_period` or `expand_account` may be used but are not required unless they are prerequisites for other tools (e.g., `load_dictionary` for `period_expanded` in R12/R13).
- **Unresolved paths**: Conflicting traces (e.g., R12/R09 vs. R12/R04) leave some tool sequences untested. Use `inspect` to verify prerequisites before applying tools.
