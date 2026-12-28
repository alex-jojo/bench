# Generate Store Totals for Period and Reporting Line

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store-level totals per period and reporting line by applying necessary worksheet tools in sequence, ensuring dependencies are met and deliverables are validated.

## Possible Strategies
1. **Expand Store Group**: Apply `expand_store` to generate `store_expanded` for store-level context.
2. **Expand Period Group**: Apply `expand_period` to generate `period_expanded` for period-level context.
3. **Map Reporting Lines**: Use `map_lines` with existing `account_index` and `dictionary_attached` to generate `mapped_rows`.
4. **Aggregate Totals**: Apply `aggregate` to produce `store_totals` for the required deliverable.

## Retrieved Lessons
- **tool-driven-output-generation**: Apply tools in sequence to generate required outputs (e.g., `store_expanded`, `mapped_rows`, `store_totals`).
- **dependency-r03-r09**: Ensure `load_dictionary` is applied when `base_worksheet` and `store_expanded` are available.
- **dependency-r03-r20**: Verify that required outputs like `source_rows` are present; if missing, publication fails.

## Execution Checklist
1. **Check for `store_expanded`**: If missing, apply `expand_store` (costs 1 work unit).
2. **Check for `period_expanded`**: If missing, apply `expand_period` (costs 1 work unit).
3. **Check for `mapped_rows`**: If missing, apply `map_lines` (requires `account_index` and `dictionary_attached`; costs 1 work unit).
4. **Apply `aggregate`**: Use `aggregate` to generate `store_totals` (costs 1 work unit).
5. **Publish**: Confirm `store_totals` is present and meets the target ("deliver one signed total per period, store and reporting line"). Use `publish` (costs 0 work units).

## Cautions
- **Single-use rule**: Do not reapply tools already performed (e.g., `expand_store` or `map_lines`).
- **Work unit management**: Track remaining work units (initially 5) to avoid exceeding limits.
- **Irreversible failures**: If `load_dictionary` or `expand_store` fail, the candidate is voided immediately.
- **Missing outputs**: If `source_rows` or other required outputs are missing, publication will fail despite `store_totals` being present.

Current observations and environment feedback always override this skill.