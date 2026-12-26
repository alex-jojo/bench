# Expand and Publish Source Rows

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Extract original postings with period, store, source account, and signed amount details by expanding accounting groups and validating outputs before publication.

## Possible Strategies
1. Expand store, account, and period groups to materialize grouping keys
2. Validate that required outputs (source_rows) are available
3. Publish when worksheet meets deliverable criteria

## Retrieved Lessons
- Expanding store_expanded, account_expanded, and period_expanded in any order (legal reordering) enables publication of source_rows (dependency-r04-r08)
- Skipping any expansion step prevents source_rows generation (dependency-r04-r08)
- Publication requires all three expansions to be complete (dependency-r04-r08)

## Execution Checklist
1. Expand store group using `expand_store` to materialize store_expanded
2. Expand account group using `expand_account` to materialize account_expanded
3. Expand period group using `expand_period` to materialize period_expanded
4. Verify presence of source_rows in available_outputs
5. Execute `publish` when worksheet meets deliverable criteria

## Cautions
- Avoid reapplying already-performed operations (e.g., expanding a group multiple times)
- Monitor work units for single-use processing constraints
- Ensure all three expansions are complete before publication
- If source_rows are not available after expansions, recheck expansion order or verify group exposure