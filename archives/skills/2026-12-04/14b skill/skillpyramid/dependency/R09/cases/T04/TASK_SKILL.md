# Store Close Schedule Optimization

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Structured-data-processing for delivering store_totals with minimal resource consumption, adhering to single-use operation constraints.

## Possible Strategies
Execute required expansions, mapping, and aggregation in sequence while reusing pre-existing outputs and respecting single-use constraints. Prioritize expansion of outermost groups (store, period, account) before mapping and aggregation.

## Retrieved Lessons
- **dependency-r09-r07**: Optimal workflow for store close schedule (total/calls/resource management) confirms load_dictionary → map_lines → aggregate → publish sequence when expansions are pre-existing.
- **group-expansion-data-processing-workflow**: High-level pattern confirms expansion of outermost groups (store, period, account) first, followed by dictionary attachment, mapping, and aggregation.
- **dependency-r09-r06**: Index, load, map, publish workflow for reporting-line detail validates index_accounts → load_dictionary → map_lines dependency chain for mapped_rows.

## Execution Checklist
1. Use `expand_store` to generate `store_expanded` (outermost group expansion).
2. Use `expand_period` to generate `period_expanded`.
3. Use `expand_account` to generate `account_expanded` (provides source_rows).
4. Use `index_accounts` to create `account_index`.
5. Use `load_dictionary` to attach the account dictionary.
6. Use `map_lines` to assign reporting lines, producing `mapped_rows`.
7. Use `aggregate` to produce `store_totals` (required deliverable).
8. Use `publish` to submit the worksheet when `store_totals` is available.

## Cautions
- Single-use operations may void the candidate if reapplied after initial execution.
- Work unit exhaustion (7 units) prevents processing attempts beyond step 7.
- Expansion operations only affect outermost groups; nested groups must be explicitly expanded.
- Publication must occur only when `store_totals` is fully validated and no voided operations exist.
- If `source_rows` are missing after `expand_account`, the mapping step will fail due to missing prerequisites.

Current observations and environment feedback always override this skill.