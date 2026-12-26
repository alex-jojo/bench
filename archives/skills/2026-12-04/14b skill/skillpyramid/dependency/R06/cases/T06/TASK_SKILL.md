# Store Total Aggregation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store-level totals grouped by period and reporting line using worksheet processing tools while respecting dependencies and resource constraints.

## Possible Strategies
1. Expand period and store groups to unlock source data
2. Build account index if missing
3. Map source rows to reporting lines
4. Aggregate mapped data into store_totals
5. Publish when deliverable is complete

## Retrieved Lessons
- From data-preparation-output-workflow: Operations must follow prerequisite chains (expand → index → map → aggregate)
- From dependency-r06-r10: Period/store expansion and account indexing are prerequisites for mapping
- From dependency-r06-r01: Account expansion is already satisfied via starting_stock

## Execution Checklist
1. **Verify prerequisites**:
   - Use `inspect` to confirm availability of `account_expanded` (already in starting_stock)
   - Check if `period_expanded` and `store_expanded` exist in available_outputs

2. **Expand required groups**:
   - If missing, execute `expand_period` followed by `expand_store` to unlock source rows

3. **Build account index**:
   - If `account_index` is missing, run `index_accounts` to link postings to supplier records

4. **Map reporting lines**:
   - Execute `map_lines` to assign reporting lines to source rows (requires `source_rows` from expanded store)

5. **Aggregate data**:
   - Run `aggregate` with grouping keys (period, store, reporting line) to produce `store_totals`

6. **Final validation**:
   - Use `inspect` to confirm `store_totals` is present in available_outputs
   - Ensure no operations were applied with missing prerequisites

7. **Publish deliverable**:
   - Execute `publish` when worksheet meets target requirements

## Cautions
- Avoid reusing operations already performed by the supplier
- Do not apply `aggregate` without first completing `map_lines`
- Monitor work_units (max 6) and remaining_calls (max 8) to prevent resource exhaustion
- If `source_rows` are missing after expanding store, check if `dictionary_attached` is available as prerequisite
- If `account_index` is missing but `account_expanded` exists, ensure `index_accounts` is executed before mapping

Current observations and environment feedback always override this skill.