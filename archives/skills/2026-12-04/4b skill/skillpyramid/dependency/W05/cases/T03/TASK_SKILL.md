# Produce Formed Core Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To generate the "formed core output" by executing the core-forming process directly on the supplied stock, as no prior processing steps are required.

## Possible Strategies
Execute the `form_core` tool to generate the required output, then submit via `finish_work_order` as no other processing steps are required.

## Retrieved Lessons
- `form_core` (produces required output)
- `finish_work_order` (submission method)

## Execution Checklist
1. **Run the core-forming station** using the `form_core` tool to produce the "formed core" output. This step requires no prior processing since the starting stock contains no pre-processed outputs.
2. **Submit the completed product** via the `finish_work_order` tool to finalize the work order. This is valid as the target output ("formed core") is achieved.

## Cautions
- No prerequisites are needed since the starting stock indicates no prior processing has been performed.
- Avoid unnecessary steps that could waste work units. Only execute `form_core` and `finish_work_order` as required.
- If the `form_core` tool fails due to missing inputs, recheck the starting stock and ensure all required resources are available. However, based on the task context, no prior processing is required, so this step should succeed.