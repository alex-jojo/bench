# Year-End Adjustment Aggregation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store_totals with signed totals per period/store/reporting line while preserving year-end adjustment batch entries. Requires sequential group expansion, account indexing, line mapping, and aggregation.

## Possible Strategies
1. Confirm store_expanded, account_expanded, and period_expanded are available from starting_stock
2. Execute index_accounts to create account_index (required for mapping)
3. Run map_lines to produce mapped_rows using expanded groups
4. Apply aggregate to generate store_totals with period/store/reporting line grouping
5. Publish store_totals after verification

## Retrieved Lessons
- Use expand-group for sequential store/account/period expansion (dependency-r03-r08)
- Require index_accounts before map_lines (dependency-r03-r10)
- Map_lines must succeed before aggregation (dependency-r03-r16)
- Aggregate requires all group expansions to be complete (dependency-r03-r07)

## Execution Checklist
- [ ] Verify store_expanded, account_expanded, period_expanded in available_outputs
- [ ] Execute index_accounts (produces account_index)
- [ ] Run map_lines (produces mapped_rows)
- [ ] Apply aggregate (produces store_totals)
- [ ] Confirm store_totals contains signed totals per period/store/reporting line
- [ ] Ensure year-end adjustment batch entries remain unaltered
- [ ] Publish store_totals when all requirements are met

## Cautions
- Cannot proceed without all three group expansions
- Account_index is required before map_lines
- Work units (4) must suffice for aggregation
- Preserve base_worksheet until final publication
- Failed map_lines or aggregation voids the order

Current observations and environment feedback always override this skill.