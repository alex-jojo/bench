# Hierarchical Worksheet Aggregation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Hierarchical Worksheet Aggregation for delivering store-level totals grouped by period, store, and reporting line.

## Possible Strategies
1. Expand nested groups (account, period, store) to unlock source data
2. Index accounts to link source accounts to supplier records
3. Map source rows to reporting lines
4. Aggregate grouped data into store_totals

## Retrieved Lessons
- From "hierarchical-worksheet-processing": Structured workflow for unlocking and processing hierarchical worksheet data through expansion, indexing, mapping, and aggregation.
- From "dependency-r06-r05": Index accounts first to enable reporting-line mapping, and expand store to unlock source rows.
- From "dependency-r06-r08": Sequential expansion of account, period, and store groups reveals source rows when required.
- From "dependency-r06-r10": Period expansion precedes store expansion in some contexts to unlock prerequisites for mapping.

## Execution Checklist
1. **Check Initial State**: Verify availability of base_worksheet and starting_stock outputs.
2. **Expand Groups**: 
   - Use `expand_account` to unlock account data
   - Use `expand_period` to unlock period data
   - Use `expand_store` to unlock source_rows
3. **Index Accounts**: Apply `index_accounts` to link source accounts to supplier records if account_index is missing.
4. **Map Lines**: Execute `map_lines` after source_rows and account_index are available to assign reporting lines.
5. **Aggregate**: Use `aggregate` to produce store_totals grouped by period, store, and reporting line.
6. **Publish**: Submit the worksheet when store_totals is available and all deliverables are met.

## Cautions
- Single-use operations must be ordered correctly to avoid voiding candidates (e.g., map_lines requires source_rows and account_index).
- Work unit limits (7 available) require efficient operation sequencing (expanding all three groups costs 3 units).
- Missing prerequisites (e.g., unexpanded groups) will void processing attempts.
- Resource constraints may require prioritizing critical path operations (e.g., expanding store first if source_rows are needed for mapping).

Current observations and environment feedback always override this skill.