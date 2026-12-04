# Store Total Generation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data-aggregation-workflow to deliver one signed total per period, store, and reporting line using store_totals as the required output

## Possible Strategies
1. Expand period and store groups to unlock source data
2. Load dictionary to prepare for reporting line mapping
3. Map postings to reporting lines
4. Aggregate by required dimensions
5. Publish final store totals

## Retrieved Lessons
- expansion-tool-selection-and-application-for-output-materialization: Selects appropriate expansion tools based on required outputs
- group-expansion-output-materialization: Uses correct expansion tools to unlock group data
- dependency-r05-r07: Workflow for store total generation involving expansion and aggregation

## Execution Checklist
1. **Check missing outputs**: Verify worksheet lacks period_expanded, store_expanded, and source_rows
2. **Expand period group**: Apply `expand_period` to unlock period_expanded
3. **Expand store group**: Apply `expand_store` to unlock store_expanded and source_rows
4. **Load dictionary**: Apply `load_dictionary` to attach account dictionary
5. **Map lines**: Apply `map_lines` to assign reporting lines to source_rows, producing mapped_rows
6. **Aggregate**: Apply `aggregate` to produce store_totals by grouping on period, store, and reporting line
7. **Publish**: Use `publish` when store_totals is available in available_outputs

## Cautions
- Avoid reusing already performed operations (e.g., if store_expanded already exists)
- Ensure work units are sufficient for each step (6 units available)
- Verify grouping keys match required dimensions (period, store, reporting line)
- If account_index is missing, consider `index_accounts` as a potential prerequisite
- Publication requires store_totals to be present in available_outputs

Current observations and environment feedback always override this skill.