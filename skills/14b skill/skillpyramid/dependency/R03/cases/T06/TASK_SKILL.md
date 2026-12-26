# Store Close Schedule Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store_totals output with one signed total per period, store, and reporting line combination using worksheet data and limited resources.

## Possible Strategies
1. Expand period group to unlock source_rows
2. Map source_rows to reporting lines
3. Aggregate by period-store-line combinations
4. Publish when store_totals is available

## Retrieved Lessons
- Period expansion (expand_period) is required to unlock source_rows for mapping (dependency-r03-r20)
- Store, account, and period expansions are typically required for source row generation (dependency-r03-r08)
- Mapping requires source_rows and produces mapped_rows prerequisite for aggregation (dependency-r03-r05)
- Aggregation produces store_totals when given mapped_rows and grouping keys (aggregate tool)

## Execution Checklist
1. [Verify] Confirm store_expanded is available in starting_stock
2. [Expand] Apply expand_period to unlock source_rows (required for mapping)
3. [Map] Use map_lines to assign reporting lines to source_rows
4. [Aggregate] Apply aggregate with grouping keys: period, store, reporting line
5. [Publish] Submit worksheet when store_totals is available

## Cautions
- Single-use operations must be applied only once (expand_period, map_lines, aggregate)
- Resource constraints (6 work units, 8 calls) require precise sequencing
- Aggregation requires mapped_rows as prerequisite
- Publication fails if store_totals is incomplete or prerequisites unmet
- Avoid redundant expansions (store_expanded already in starting_stock)

Current observations and environment feedback always override this skill.