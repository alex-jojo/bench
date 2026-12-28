# Use Aggregate to Produce Store Totals

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
This skill encapsulates the pattern of applying the aggregate tool to produce store_totals, which is the required output for the task, enabling successful publication.

## Possible Strategies
Apply the aggregate tool to generate store_totals, then publish.

## Retrieved Lessons
- use-specific-tool-for-required-output: Apply the specific tool (aggregate) to generate the required output (store_totals).
- dependency-r11-r07: Aggregate is used after index_accounts and map_lines, but in this case, those steps may not be necessary as aggregate can produce store_totals directly.

## Execution Checklist
1. Call the aggregate tool to produce store_totals.
2. Verify that store_totals is present in available_outputs.
3. Publish the worksheet once store_totals is available.

## Cautions
- Ensure that the aggregate tool is applied correctly with the right grouping keys.
- Do not reapply the aggregate tool after it has been used, as it is single-use.
- Check that store_totals is present before publishing to avoid invalid submission.

Current observations and environment feedback always override this skill.