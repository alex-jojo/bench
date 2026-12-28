# Shape Joint Direct Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Directly generate the shaped joint output (`output:shape_joint`) when no prior processing steps are required, as indicated by the empty starting stock.

## Possible Strategies
Use the `shape_joint` tool directly to produce the target output, bypassing intermediate steps like joint activation or core formation since no prior processing has been performed.

## Retrieved Lessons
- **product-manufacturing-process-workflow**: Direct output pathway for `shape_joint` when no prerequisites are present.
- **dependency-w08-r01**: No prior processing is required, confirming `shape_joint` can be executed standalone.
- **dependency-w08-r17**: Supplied stock state validation ensures no missing prerequisites.

## Execution Checklist
1. **Confirm no prior processing**: Verify `starting_stock` indicates no operations have been performed (as per task context).
2. **Run shape_joint tool**: Execute `shape_joint` to generate `output:shape_joint`.
3. **Submit via finish_work_order**: Use `finish_work_order` to end the work order once the target output is achieved.

## Cautions
- **No missing prerequisites**: If `shape_joint` requires inputs not present in `starting_stock`, the order will fail immediately.
- **Single-use processing**: Repeating `shape_joint` after it has been completed invalidates the workpiece.
- **Resource constraints**: Ensure sufficient work units are available (24 in this case) to execute the step.

Current observations and environment feedback always override this skill.