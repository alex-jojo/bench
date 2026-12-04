# Store Close Aggregation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store_totals by expanding necessary groups, indexing accounts, mapping lines, and aggregating while respecting resource constraints

## Possible Strategies
1. Confirm store_expanded is available from starting_stock
2. Expand account groups if account_index is missing
3. Expand period groups if period_expanded is missing
4. Index accounts to create mapping references
5. Map original postings to reporting lines
6. Aggregate by period/store/reporting line
7. Publish when store_totals is complete

## Retrieved Lessons
- Store expansion (expand_store) is foundational for key materialization (dependency-r03-r01)
- Account indexing must precede line mapping (dependency-r03-r05)
- Period expansion is required for period key materialization (dependency-r03-r18)
- Publish only when required output is fully materialized (dependency-r03-r20)

## Execution Checklist
1. [Inspect] Verify store_expanded is available in starting_stock
2. [If missing] Apply expand_store to materialize store keys
3. [If account_index missing] Apply index_accounts to link source accounts
4. [If period_expanded missing] Apply expand_period to expose period groups
5. [If source_rows missing] Confirm via inspect before proceeding
6. Apply map_lines to assign reporting lines to postings
7. Apply aggregate with grouping keys (period, store, reporting line)
8. [Inspect] Confirm store_totals is available in available_outputs
9. Apply publish to submit the completed worksheet

## Cautions
- Avoid redundant expansions that void processing candidates
- Monitor work_units to prevent failed aggregation attempts (max 6 units)
- Ensure mapping completeness before aggregation
- Respect one-time use constraints for all processing tools
- Do not apply aggregate until mapped_rows is available
- Verify period_expanded is required even if store_expanded is present

Current observations and environment feedback always override this skill.