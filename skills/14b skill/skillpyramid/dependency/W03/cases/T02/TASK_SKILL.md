# Tuning-Station Output Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Direct-output-generation for the tuning-station output (output:tune_unit) when no prior processing operations are present in the starting stock.

## Possible Strategies
Directly execute the tuning station operation to produce the required output, then submit the result using the designated submission tool. This approach is supported by prior evidence where direct execution succeeded when no prerequisites were listed.

## Retrieved Lessons
- **dependency-w03-r07** (Direct Tuning-Unit Production with Pre-Calibrated Fixture): Confirms that when output:calibrate_bench is available, tune_unit can be executed directly. While this prerequisite is not present here, the absence of listed starting operations suggests no dependencies are required in this configuration.
- **dependency-w03-r03** (Direct Joint Activation for Target Output): Demonstrates that when no prior processing exists, tools like activate_joint or tune_unit can be executed directly without intermediate steps.

## Execution Checklist
1. Execute `tune_unit` to generate output:tune_unit (requires 1 work unit, 1 call).
2. Use `inspect` to confirm output:tune_unit is available in available_outputs and that no errors were reported.
3. Submit the completed product using `finish_work_order` (costs 0 work units, 0 calls).

## Cautions
- Ensure no hidden dependencies exist for `tune_unit` (tool definitions do not explicitly list inputs, so this remains a risk).
- Verify that the workpiece has sufficient work units (24 available) and remaining calls (32) to complete the operation.
- Confirm that the submission tool (`finish_work_order`) is correctly specified for the target output.

Current observations and environment feedback always override this skill.