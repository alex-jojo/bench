# Source Posting Register

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver one original posting per row with period, store, source account, and signed amount metadata by expanding required groups and validating output completeness.

## Possible Strategies
1. Expand account, period, and store groups to unlock source_rows availability
2. Verify source_rows appears in available_outputs
3. Publish when deliverable criteria are met

## Retrieved Lessons
- **Group Expansion Necessity**: Expanding account, period, and store groups (via `expand_account`, `expand_period`, `expand_store`) is required to make `source_rows` available (from dependency-r06-r08)
- **Single-Use Constraint**: Expansion tools are single-use; reapplying them after output is available voids the candidate (from direct-group-expansion)
- **Work Unit Efficiency**: Three expansions (3 work units) plus publish (0 work units) fits within the 3 work unit budget

## Execution Checklist
1. **Check Initial State**: Confirm `source_rows` is missing from `available_outputs` and `base_worksheet` is present
2. **Expand Groups**:
   - Apply `expand_account` to produce `account_expanded`
   - Apply `expand_period` to produce `period_expanded`
   - Apply `expand_store` to produce `store_expanded`
3. **Verify Availability**: Inspect `available_outputs` to confirm `source_rows` is now present
4. **Publish**: Use `publish` when worksheet meets deliverable requirements (source_rows with required metadata)

## Cautions
- **Work Unit Limit**: Only 3 work units available - expansions must be prioritized
- **Single-Use Processing**: Reapplying any expansion tool after output is available will void the candidate
- **No Redundant Steps**: This workflow bypasses indexing/mapping as source_rows is available via group expansions
- **Prerequisite Dependency**: Requires `base_worksheet` to be present in starting_stock

Current observations and environment feedback always override this skill.