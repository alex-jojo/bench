# Source Posting Extraction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Extract original postings with period, store, source account, and signed amount from a worksheet using minimal processing steps.

## Possible Strategies
Expand period and store groups to unlock source_rows, then publish. This approach leverages the availability of account_expanded in starting_stock and avoids unnecessary steps like mapping or aggregation.

## Retrieved Lessons
- **Group Expansion Sequence**: Expanding period and store groups (as per dependency-r06-r08) directly unlocks source_rows, eliminating the need for mapping or indexing.
- **Resource Efficiency**: This sequence uses 3 calls (expand_period, expand_store, publish) within the 4 remaining calls limit.
- **Prerequisite Validation**: Relies on account_expanded being pre-available in starting_stock, as confirmed by initial_observation.

## Execution Checklist
1. **Expand Period**: Use `expand_period` to open the period group (1 call)
2. **Expand Store**: Use `expand_store` to open the store group (2nd call)
3. **Verify Source Rows**: Confirm `source_rows` are available in available_outputs
4. **Publish**: Submit worksheet using `publish` (3rd call)

## Cautions
- Assumes `account_expanded` is already present in starting_stock
- Requires exact field matching in source_rows (period, store, source account, signed amount)
- If source_rows not available after expansion, consider additional steps like `map_lines` or `load_dictionary` (but these would exceed call limits)
- Monitor work units: 2 units remain after 3 calls

Current observations and environment feedback always override this skill.