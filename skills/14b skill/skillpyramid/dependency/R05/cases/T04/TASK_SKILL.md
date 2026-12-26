# Worksheet Aggregation Pipeline

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data-processing-pipeline to deliver store totals by expanding worksheet groups, mapping transactions, and aggregating by period/store/reporting line.

## Possible Strategies
1. Expand store, account, and period groups sequentially to unlock source_rows
2. Load dictionary to enable reporting line mapping
3. Map original postings to reporting lines
4. Aggregate by period/store/reporting line dimensions
5. Publish when store_totals is validated

## Retrieved Lessons
- **group-expansion-key-materialization**: Expanding worksheet groups (`expand_store`, `expand_account`, `expand_period`) is required to materialize source data structures before mapping/aggregation
- **dependency-r05-r08**: Expanding all three groups in sequence generates source_rows, which is a prerequisite for mapping and aggregation
- **dependency-r05-r11**: Period expansion must occur after outermost groups (store/account) are expanded to avoid irreversible failures

## Execution Checklist
1. Check if `store_expanded` is in available_outputs. If missing, apply `expand_store` (costs 1 work unit)
2. Check if `account_expanded` is in available_outputs. If missing, apply `expand_account` (costs 1 work unit)
3. Check if `period_expanded` is in available_outputs. If missing, apply `expand_period` (costs 1 work unit)
4. Verify `source_rows` appears in available_outputs after group expansions
5. Apply `load_dictionary` to attach account dictionary (costs 1 work unit)
6. Apply `map_lines` to assign reporting lines (costs 1 work unit)
7. Apply `aggregate` to produce `store_totals` (costs 1 work unit)
8. Confirm `store_totals` matches deliverable requirements
9. Apply `publish` to submit worksheet (costs 0 work units)

## Cautions
- Expansion order matters: `expand_store` → `expand_account` → `expand_period` to satisfy outermost-group constraints
- Aggregation requires complete mapping first; applying `aggregate` before `map_lines` will fail
- Work unit budget (7) allows 6 processing steps; avoid redundant operations
- Publication will fail if `store_totals` is incomplete or if any required output is missing
- If `source_rows` is not generated after group expansions, consider missing prerequisites like `dictionary_attached` or incomplete data linkage

Current observations and environment feedback always override this skill.