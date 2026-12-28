# Shape Joint Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Direct manufacturing of the shaped joint output when no prior processing steps are indicated in the starting stock.

## Possible Strategies
Execute the `shape_joint` tool directly to generate the target output, as no prerequisites are required based on the starting stock status.

## Retrieved Lessons
- **sequential-core-processing-workflow**: The `shape_joint` step is a direct output step in a sequential workflow.
- **product-processing-workflow**: Final submission via `finish_work_order` is required after successful processing.

## Execution Checklist
1. Confirm no prior operations are required (starting stock is empty).
2. Run `shape_joint` to produce the shaped joint output.
3. Verify `shaped_joint` is in `available_outputs`.
4. Submit the product via `finish_work_order`.

## Cautions
- Ensure no prior operations are required before executing `shape_joint`.
- Verify the output matches the target requirements before submission.
- Do not skip the submission step, as it is required to end the work order.

Current observations and environment feedback always override this skill.