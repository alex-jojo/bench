# Produce Shaped Joint Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the shaped joint output directly when no prior processing operations have been performed on the supplied stock.

## Possible Strategies
Run the joint-shaping station to generate the required shaped joint output in a single step, as no prior processing is required due to the empty starting stock state.

## Retrieved Lessons
- **sequential-core-processing-schema**: Direct output pathway for shape_joint when no prerequisites are present.
- **sequential-core-processing-workflow**: Single-step execution for shape_joint when starting_stock is empty.
- **dependency-w06-r04**: Validate that shape_joint can be executed directly when its input (activated joint) is available in the starting stock.

## Execution Checklist
1. Confirm that no prior processing operations have been performed (starting_stock is empty).
2. Execute `shape_joint` to produce the required output.
3. Verify that `output:shape_joint` is available in available_outputs.
4. Submit the completed product using `finish_work_order`.

## Cautions
- Ensure no prior operations are required; verify work_units (24 available) suffice for this single-step process.
- If `shape_joint` fails, no further steps can be taken as the workpiece is permanently scrapped.
- The submission tool `finish_work_order` must be used when the target output is achieved.