# Source Posting Register

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate source_rows by expanding account/period groups, mapping original postings, and publishing when worksheet meets target format.

## Possible Strategies
1. Expand account group to unlock mapping prerequisites
2. Expand period group for temporal grouping
3. Map lines to assign reporting lines to original postings
4. Publish when source_rows are confirmed available

## Retrieved Lessons
- Expand account/period groups first (dependency-r03-r08)
- Mapping requires account expansion (expand-account)
- Period expansion needs account expansion (period-expansion-requires-account-expansion)

## Execution Checklist
1. **Check starting_stock**: Confirm store_expanded is present
2. **Expand account**:
   - Apply `expand_account` tool
   - Verify `account_expanded` appears in `available_outputs`
3. **Expand period**:
   - Apply `expand_period` tool
   - Confirm `period_expanded` is available
4. **Map lines**:
   - Apply `map_lines` tool
   - Ensure `mapped_rows` appears in `available_outputs`
5. **Inspect worksheet**:
   - Use `inspect` to confirm `source_rows` is now available
6. **Publish**:
   - Apply `publish` tool when worksheet meets target format

## Cautions
- Avoid redundant expansions already in starting_stock
- Monitor work_units: mapping/aggregate operations consume work_units
- Ensure publication only when source_rows are confirmed
- If `source_rows` not available after expansions, consider alternative mapping paths
- Remaining_calls limit: 4 actions allowed (expand_account, expand_period, map_lines, publish)
- Work_units: 2 units available for mapping/aggregate operations

Current observations and environment feedback always override this skill.