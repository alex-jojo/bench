

# Skill: Execute Task Workflow with Prerequisite Validation

## Application Procedure
1. **Inspect** the worksheet to identify missing outputs and available resources.
2. **Sequence Operations** based on required deliverable:
   - For `store_expanded`: Apply `expand_store` (no prior steps required).
   - For `account_expanded`: Apply `expand_account` (no prior steps required).
   - For `period_expanded`: Apply `expand_period` after `store_expanded` and `account_expanded` are present.
   - For `mapped_rows`: Execute `index_accounts` → `expand_period` → `map_lines` (requires `source_rows` from `base_worksheet`).
   - For `store_totals`: Execute `index_accounts` → `map_lines` → `aggregate`.
   - For `account_index`: Apply `load_dictionary` → `index_accounts`.
   - For `source_rows`: Apply `expand_period` (no prior steps required).
3. **Publish** immediately when the required deliverable is available in `available_outputs`.

## Conditional Rules
- **Prerequisite Checks**:
  - `expand_account`, `expand_period`, `expand_store` require `source_rows` (from `base_worksheet` or `mapped_rows`).
  - `index_accounts` requires `dictionary_attached` (from `load_dictionary`).
  - `map_lines` requires `account_index` (from `index_accounts`) and `source_rows`.
  - `aggregate` requires `mapped_rows`.
- **Redundancy Avoidance**:
  - Skip `load_dictionary` if `dictionary_attached` is already in `starting_stock`.
  - Skip expansions (`expand_store`, `expand_account`, `expand_period`) if their outputs are already in `starting_stock`.
- **Failure Handling**:
  - If `expand_period` fails, check if `source_rows` is missing (requires `expand_store` or `map_lines`).
  - If `map_lines` fails, verify `account_index` and `source_rows` are present.

## Unresolved Cases
- **Order Dependencies**: Unclear if `expand_store`/`expand_account` are prerequisites for `expand_period` (R03 vs. R08).
- **Dictionary Requirements**: Whether `load_dictionary` is required for `index_accounts` if `dictionary_attached` is missing (R12 vs. R14).
- **Publication Timing**: Whether `source_rows` alone suffices for publication (R20) or if `map_lines` is required (R10).

## Output Requirements
- **Publish** only when the deliverable output is explicitly available in `available_outputs`.
- **Avoid Redundant Calls**: Do not reuse operations that void the candidate (e.g., `load_dictionary` when `dictionary_attached` is present).

## Notes
- **Inspect** before each operation to confirm prerequisites and available outputs.
- **Minimize Calls**: Prioritize operations that directly produce the deliverable (e.g., `expand_store` for `store_expanded`, `map_lines` for `mapped_rows`).