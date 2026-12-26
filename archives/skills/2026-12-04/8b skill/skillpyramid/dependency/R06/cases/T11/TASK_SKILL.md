# Source Posting Expansion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Prepare the worksheet with source postings containing period, store, source account, and signed amount by expanding necessary groups and publishing the result.

## Possible Strategies
1. Expand period and store groups to unlock source_rows availability
2. Verify required outputs are present before publishing

## Retrieved Lessons
- **direct-group-expansion**: Expand account, period, and store groups to enable source_rows publication (dependency-r06-r08)
- **single-use processing**: Avoid redundant expansions (dependency-r06-r02)
- **work unit constraints**: Use minimal steps to stay within 2 work units (dependency-r06-r08)

## Execution Checklist
1. **Check available outputs**: Confirm `account_expanded` is present from starting_stock
2. **Expand period**: Apply `expand_period` if `period_expanded` is missing
3. **Expand store**: Apply `expand_store` if `store_expanded` is missing
4. **Verify source_rows**: Confirm `source_rows` appears in `available_outputs` after expansions
5. **Publish**: Use `publish` when worksheet meets deliverable requirements

## Cautions
- **Work unit limit**: Only 2 work units available - avoid unnecessary steps
- **Single-use expansions**: Reapplying expansion tools after output is available voids the candidate
- **Prerequisites**: Ensure groups are not already expanded before applying tools
- **Call limit**: 4 remaining calls - use efficiently (3 calls for expansions + publish)

Current observations and environment feedback always override this skill.