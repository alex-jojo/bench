# Produce Shaped Joint Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `output:shape_joint` directly via the `shape_joint` tool when no initial processing has been performed, ensuring minimal calls and resource efficiency.

## Possible Strategies
1. Execute the `shape_joint` tool to produce the required output.
2. Submit the result via `finish_work_order` as no intermediate steps are needed.

## Retrieved Lessons
- **product-acceptance-processing-pipeline**: Direct output submission is valid when the target is achieved via the required tool.
- **sequential-processing-pipeline**: Single-step execution is sufficient when no prerequisites exist.

## Execution Checklist
1. **Run `shape_joint`**: Execute the joint-shaping station to generate `output:shape_joint`.
2. **Submit via `finish_work_order`**: Confirm the output is available and submit the product for acceptance.

## Cautions
- No prerequisites exist, but ensure `work_units` are sufficient for tool execution.
- Avoid redundant steps (e.g., `form_core`, `treat_core`) as they are unnecessary for this target.
- Verify `available_outputs` after processing to confirm `output:shape_joint` is present before submission.

Current observations and environment feedback always override this skill.