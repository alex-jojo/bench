# Produce Formed Core Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:form_core` directly using the dedicated `form_core` tool when no prerequisites are required.

## Possible Strategies
1. Execute the `form_core` tool directly as it requires no prerequisites based on starting_stock
2. Verify output availability via inspection
3. Submit completed output using `finish_work_order`

## Retrieved Lessons
- **direct-single-output-processing**: Execute dedicated tool for single output when no prerequisites are required
- **dependency-w01-r11**: Confirm `activated_joint` (starting stock) and `calibrated_fixture` (from `calibrate_bench`) are available before processing
- **dependency-w01-r06**: Use shared atomic skill pattern for standalone calibration tasks

## Execution Checklist
1. **Verify prerequisites**: Confirm starting_stock shows no prior processing operations
2. **Execute tool**: Run `form_core` to produce `output:form_core`
3. **Inspect output**: Use `inspect` to confirm `output:form_core` appears in `available_outputs`
4. **Submit work**: Use `finish_work_order` to complete the task

## Cautions
- Ensure starting_stock confirms no prerequisites are required
- Verify sufficient work_units (24 available) and remaining_calls (32)
- Do not execute if prerequisites like `calibrated_fixture` are missing
- Always inspect before submission to confirm output availability

Current observations and environment feedback always override this skill.