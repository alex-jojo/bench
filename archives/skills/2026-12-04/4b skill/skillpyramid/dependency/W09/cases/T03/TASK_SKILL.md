# Produce Shaped Joint

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the shaped joint output by directly executing the shape_joint tool and submitting the result via the designated submission tool.

## Possible Strategies
Execute the shape_joint processing tool to generate the required output. Since no prerequisites are indicated in the starting stock, this step can be performed immediately. Once the output is available, submit it using the finish_work_order tool.

## Retrieved Lessons
- The shape_joint tool directly produces the target output (output:shape_joint), matching the task requirement.
- The finish_work_order submission tool is explicitly provided for delivery when the output meets the target.

## Execution Checklist
1. Run the shape_joint tool to produce the shaped joint output.
2. Verify the output is available (output:shape_joint) via inspection or environmental feedback.
3. Submit the produced output using the finish_work_order tool to end the work order.

## Cautions
- No prerequisites are listed in the starting stock, so the shape_joint can be executed immediately.
- Ensure the submission tool (finish_work_order) is used only when the output meets the target specifications.
- Do not attempt additional processing steps (e.g., calibrate_bench, assemble_unit) unless explicitly required by the task rules.