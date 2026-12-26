# Account-Store Aggregation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Financial aggregation to deliver store_totals grouped by period, store, and reporting line.

## Possible Strategies
1. Expand period and store groups to unlock necessary data
2. Map postings to reporting lines using indexed accounts
3. Aggregate mapped data by period-store-line combinations
4. Publish when store_totals is complete

## Retrieved Lessons
- From dependency-r07-r05: Sequence index_accounts → expand_store → map_lines → publish is valid when source_rows are missing
- From dependency-r07-r07: Aggregation requires mapped_rows as prerequisite
- From dependency-r07-r12: Dictionary attachment is prerequisite for account indexing

## Execution Checklist
1. **Check prerequisites**: Confirm account_index and dictionary_attached are present in starting_stock
2. **Expand period group**: Use `expand_period` to unlock period data if not already available
3. **Expand store group**: Use `expand_store` to expose source_rows (required for mapping)
4. **Map postings**: Apply `map_lines` to assign reporting lines to source_rows
5. **Aggregate data**: Use `aggregate` with grouping keys (period, store, reporting line) to produce store_totals
6. **Publish output**: Call `publish` when store_totals matches required format

## Cautions
- Single-use processing tools must be applied in correct order (e.g., cannot skip expand_store if source_rows are missing)
- Work units (5 available) and calls (7 remaining) are limited resources
- Aggregation requires mapped_rows as input; ensure this is completed before calling aggregate
- Period expansion may be required for grouping even if not explicitly mentioned in starting_stock

Current observations and environment feedback always override this skill.