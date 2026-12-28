# Produce Shaped Joint

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the shaped joint output directly using the joint-shaping station when no prior processing operations are required.

## Possible Strategies
Run the `shape_joint` tool to produce the required output, as no prior processing steps are needed. Directly submit the result via `finish_work_order` once the output is available.

## Retrieved Lessons
- **assembly-driven-manufacturing**: Joint shaping is a direct step in structured workflows, requiring no intermediate steps when starting stock is unprocessed.
- **dependency-w07-r17**: Direct output generation aligns with required shaped joint production, avoiding unnecessary steps like packaging.

## Execution Checklist
1. **Run the joint-shaping station**: Execute `shape_joint` to generate the required output. No prerequisites are needed since starting stock shows no prior operations.
2. **Submit the completed product**: Use `finish_work_order` to end the work order once `output:shape_joint` is available in `available_outputs`.

## Cautions
- Ensure the `shape_joint` tool is the only required step. No prior operations (e.g., activating or treating joints) are needed in this scenario.
- Verify that `output:shape_joint` is successfully generated before submission. If the tool fails, investigate whether an unobserved prerequisite (e.g., calibration) is required, though the current context indicates no such dependencies.
- The `finish_work_order` submission is valid only when the target output (`output:shape_joint`) is present in `available_outputs`.