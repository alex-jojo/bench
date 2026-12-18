# Ledger Close Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store-level totals grouped by period and reporting line, then publish the final deliverable.

## Possible Strategies
1. Expand period and store groups to unlock hierarchical data
2. Map source data to reporting lines using dictionary
3. Index accounts for proper grouping
4. Aggregate totals by period/store/reporting line
5. Publish the final store_totals output

## Retrieved Lessons
- Use `expand-group` for atomic group expansion (period/store)
- Load dictionary before mapping lines
- Map lines before aggregation
- Aggregate to produce store_totals directly

## Execution Checklist
1. **Expand period group** using `expand_period` to unlock period hierarchy
2. **Expand store group** using `expand_store` to unlock store hierarchy
3. **Load dictionary** (`load_dictionary`) to attach account mapping
4. **Map lines** (`map_lines`) using dictionary and expanded groups
5. **Index accounts** (`index_accounts`) on mapped source rows
6. **Aggregate totals** (`aggregate`) by period, store, and reporting line
7. **Publish** (`publish`) once `store_totals` is produced

## Cautions
- Verify all group expansions succeed before proceeding
- Ensure dictionary is loaded before mapping operations
- Monitor work units during aggregation (7 units available)
- Do not skip mapping or indexing steps
- Publish only when `store_totals` appears in available_outputs

Current observations and environment feedback always override this skill.