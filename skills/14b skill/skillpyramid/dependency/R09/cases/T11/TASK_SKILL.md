# Data Processing Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data Processing Workflow to deliver source_rows with period, store, source account, and signed amount fields populated.

## Possible Strategies
1. Expand required account group to unlock source_rows (as required by deliverable)
2. Verify source_rows meets deliverable requirements
3. Publish worksheet when criteria are satisfied

## Retrieved Lessons
- **group-expansion-for-key-materialization**: Use expand_* tools to materialize group keys before downstream operations
- **dependency-r09-r08**: Account expansion is prerequisite for source row delivery
- **dependency-r09-r20**: Publish immediately after source_rows is available to avoid overwriting

## Execution Checklist
1. [Check] Confirm "store_expanded" is in starting_stock (already available)
2. [Action] Apply "expand_account" to generate account_expanded (required for source_rows)
3. [Verify] Confirm "source_rows" is now available in available_outputs
4. [Action] Apply "publish" to submit worksheet when source_rows meets deliverable requirements

## Cautions
- Work units and call limits require strict operation ordering
- Expansions must be applied to outermost remaining groups
- Do not apply unnecessary operations like map_lines or aggregate when deliverable only requires source_rows
- Publish immediately after source_rows is available to avoid overwriting with downstream operations

Current observations and environment feedback always override this skill.