---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules
- **Publication requires target group expansion**: Expand the target group (period, account, or store) to produce the required output for publication. Other expansions are optional unless explicitly needed by the target's constraints.
- **account_index is required for map_lines**: Apply `index_accounts` to generate `account_index` before using `map_lines`. `dictionary_attached` is a prerequisite for `map_lines`.
- **store_totals requires sequence**: Apply `index_accounts` → `map_lines` → `aggregate` in sequence to generate `store_totals` for publication.
- **source_rows must be generated via map_lines**: `map_lines` is required to produce `source_rows`; base_worksheet cannot satisfy this requirement without explicit processing.
- **expand_account requires exposed account group**: `expand_account` can only be applied if the account group is exposed (as confirmed in R07/R11).
- **expand_store requires exposed store group**: `expand_store` can only be applied if the store group is exposed (as confirmed in R07/R13).
- **index_accounts requires supplier record keys**: `index_accounts` can only be applied if supplier record keys are available (as confirmed in R07/R12).

## Acceptance Criteria
- **Terminal acceptance**: Publication is accepted only when the required output (e.g., `period_expanded`, `account_expanded`, `store_expanded`, `store_totals`) is present in available_outputs.
- **Rejected operations**: Any operation that fails due to missing prerequisites (e.g., `expand_account` in R07/R11) or incorrect tool use (e.g., `map_lines` without `dictionary_attached` in R07/R15) results in irreversible failure.
- **Starting stock**: `base_worksheet` is available but cannot generate `source_rows` without `map_lines`.

## Key Observations
- **R07/R11**: `expand_account` failed because the account group was not exposed, despite `dictionary_attached` and `account_index` being present.
- **R07/R13**: `expand_store` failed because the store group was not exposed, even though `period_expanded` was available.
- **R07/R15**: `map_lines` failed due to missing `source_rows`, which required `expand_store` (but was not used in this case).
- **R07/R20**: `aggregate` failed because `mapped_rows` was missing, indicating `map_lines` was not executed.
- **R07/R01**: `period_expanded` alone was sufficient for publication, confirming minimal required steps.
- **R07/R07**: `store_totals` was achieved via `index_accounts` → `map_lines` → `aggregate`, with no expansion tools needed.

