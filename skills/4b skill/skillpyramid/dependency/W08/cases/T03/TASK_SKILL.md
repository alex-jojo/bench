# Produce Shaped Joint Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the shaped joint output directly when no prior processing steps are indicated in the starting stock.

## Possible Strategies
- Execute the `shape_joint` tool to produce the required output.
- Submit the finished product via `finish_work_order` once the output is available.

## Retrieved Lessons
- **sequential-processing-pattern**: Direct output generation is valid when no prerequisites are listed in the starting stock.
- **dependency-w08-r08**: No prior processing steps are indicated, allowing direct execution of the target tool.

## Execution Checklist
1. **Check Starting Stock**: Confirm no prior processing has been performed (as stated in the task context).
2. **Run Tool**: Execute `shape_joint` to generate `output:shape_joint`.
3. **Validate Output**: Ensure `output:shape_joint` is present in `available_outputs`.
4. **Submit**: Use `finish_work_order` to end the work order once the output is validated.

## Cautions
- **No Prerequisites**: Since no prior processing is indicated, direct execution of `shape_joint` is valid.
- **Resource Check**: Ensure sufficient work units (24 available) for the operation.
- **Submission Tool**: Use `finish_work_order` only after confirming the required output is present.