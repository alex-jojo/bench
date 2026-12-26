# Store Close Schedule Automation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data materialization with group expansion dependencies to produce store_totals for period/store/reporting line reporting.

## Possible Strategies
Follow the sequence: load dictionary → index accounts → expand groups → map lines → aggregate → publish, ensuring all prerequisites are met before irreversible processing.

## Retrieved Lessons
- **dependency-r07-r05** confirms the sequence: index_accounts → expand_store → map_lines → publish works when source_rows are missing.
- **data-materialization-abstract-pattern** establishes that group expansion (period, account, store) must precede mapping and aggregation.
- **dependency-r07-r10** validates that account and store expansion are prerequisites for mapping operations.

## Execution Checklist
1. **Check for dictionary_attachment**: If missing, use `load_dictionary` to attach the account dictionary (1 call, 1 work unit).
2. **Index accounts**: Apply `index_accounts` to create `account_index` (1 call, 1 work unit) only if `account_index` is missing.
3. **Expand groups**: 
   - If `account_expanded` is missing, use `expand_account` (1 call, 1 work unit).
   - If `store_expanded` is missing, use `expand_store` (1 call, 1 work unit) to unlock `source_rows`.
4. **Map lines**: Apply `map_lines` to produce `mapped_rows` (1 call, 1 work unit) only if `source_rows` are available.
5. **Aggregate**: Use `aggregate` with grouping keys (period, store, reporting line) to produce `store_totals` (1 call, 1 work unit).
6. **Publish**: Submit via `publish` when `store_totals` is available (1 call, 0 work units).

## Cautions
- Single-use operations (e.g., `expand_store`) cannot be retried if they fail or are applied twice.
- Verify `source_rows` availability before calling `map_lines` to avoid voiding the candidate.
- Work units are limited (7 available): avoid redundant expansions or indexing if outputs are already present.
- Aggregation requires `mapped_rows` as a prerequisite; ensure it is generated before attempting to aggregate.
- If `dictionary_attached` is missing, `index_accounts` will fail, so load the dictionary first.

Current observations and environment feedback always override this skill.