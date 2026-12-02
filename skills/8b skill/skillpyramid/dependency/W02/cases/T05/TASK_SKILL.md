# Produce Shaped Joint Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:shape_joint` directly when no prior processing steps are required, leveraging the shape_joint tool for immediate output generation.

## Possible Strategies
1. Execute the `shape_joint` tool directly as it produces the required output without dependencies.
2. Verify resource availability (work units and call limits) before initiating processing.
3. Use inspection to confirm the output is available after processing.

## Retrieved Lessons
- **dependency-w02-r03**: Direct joint processing validation confirms that `shape_joint` can be executed without prerequisites, ensuring no hidden dependencies.
- **sequential-prerequisite-validation**: While not required here, the framework emphasizes resource validation and output inspection for reliability.
- **dependency-w02-r10**: Highlights the importance of confirming output availability through inspection, aligning with post-processing verification.

## Execution Checklist
- **Verify Resources**: Ensure `work_units` ≥ 1 and `remaining_calls` ≥ 1 before executing `shape_joint`.
- **Execute Tool**: Run `shape_joint` to produce `output:shape_joint`.
- **Inspect Output**: Use `inspect` to confirm `output:shape_joint` is in `available_outputs`.
- **Submit Work Order**: Use `finish_work_order` to complete the task once the output is validated.

## Cautions
- **No Prerequisites**: Assumes no hidden dependencies; verify tool availability and resource sufficiency before execution.
- **Resource Management**: Consumes 1 work unit and 1 call. Ensure sufficient remaining resources.
- **Direct Execution**: Skipping inspection or submission may lead to rejection or incomplete tasks.

Current observations and environment feedback always override this skill.