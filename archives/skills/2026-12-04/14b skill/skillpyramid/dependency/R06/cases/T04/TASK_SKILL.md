# Worksheet Aggregation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data-aggregation-workflow to produce store_totals with one signed total per period, store, and reporting line combination.

## Possible Strategies
1. Expand required groups (account, period, store) to unlock source data
2. Attach account dictionary if missing
3. Index accounts to link postings to supplier records
4. Map source rows to reporting lines
5. Aggregate mapped data by period/store/reporting line
6. Validate and publish store_totals

## Retrieved Lessons
- **data-preparation-output-workflow**: Ensures prerequisite management for worksheet processing (expansions → indexing → mapping → aggregation)
- **dependency-r06-r10**: Confirms expand_period → expand_store → index_accounts → map_lines sequence for source_rows and mapping
- **dependency-r06-r07**: Validates index_accounts → map_lines → aggregate → publish sequence for store_totals delivery

## Execution Checklist
1. **Verify prerequisites**: Use `inspect` to confirm missing outputs (account_expanded, dictionary_attached, source_rows, etc.)
2. **Expand groups**:
   - `expand_account` (if account_expanded is missing)
   - `expand_period` (to unlock period-specific data)
   - `expand_store` (to generate source_rows)
3. **Attach dictionary**:
   - `load_dictionary` (if dictionary_attached is missing)
4. **Index accounts**:
   - `index_accounts` (requires account_expanded and dictionary_attached)
5. **Map lines**:
   - `map_lines` (requires source_rows and account_index)
6. **Aggregate**:
   - `aggregate` (requires mapped_rows, groups by period/store/reporting line)
7. **Publish**:
   - `publish` (when store_totals is fully materialized in available_outputs)

## Cautions
- Operations are single-use and irreversible. Reusing an operation with missing prerequisites voids the candidate.
- Aggregation requires mapped_rows as prerequisite; do not call `aggregate` before `map_lines`.
- Expansions must be performed on outermost groups first (e.g., `expand_store` before accessing source_rows).
- Resource constraints: 7 work units and 9 calls available. Each processing step (expand, index, map, aggregate) consumes 1 work unit and 1 call.
- If `dictionary_attached` is missing, `load_dictionary` must be called before `index_accounts`.

Current observations and environment feedback always override this skill.