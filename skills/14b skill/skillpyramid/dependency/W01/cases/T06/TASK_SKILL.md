# Calibrated Fixture Production Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Direct-output-generation for producing the calibrated fixture output (output:calibrate_bench) when the activated joint output is pre-supplied in starting_stock.

## Possible Strategies
Leverage direct-tool-execution for calibrate_bench since the required output is explicitly achievable with available resources and the activated joint is already present in starting_stock. No intermediate steps are required.

## Retrieved Lessons
- **direct-tool-execution**: Confirms that tools like calibrate_bench can be executed directly when their target output is the sole requirement and no prerequisites are explicitly stated.
- **dependency-w01-r04**: Validates that activated joint availability in starting_stock permits direct execution of joint-related tools without additional processing.
- **dependency-w01-r18**: Contextualizes fixture calibration as a standalone step in product assembly workflows.

## Execution Checklist
1. Use `inspect` to confirm `output:activate_joint` is present in starting_stock (as stated in task_instruction)
2. Execute `calibrate_bench` directly using the available tool (no prerequisites required)
3. Use `inspect` to verify `output:calibrate_bench` appears in available_outputs
4. Submit via `finish_work_order` when the target output is achieved

## Cautions
- Ensure `calibrate_bench` has no hidden prerequisites not mentioned in starting_stock (e.g., fixture setup or core treatment)
- Verify sufficient work_units (24 available) to execute calibrate_bench (costs 1 work unit)
- Confirm submission only occurs after successful calibration output is detected in available_outputs

Current observations and environment feedback always override this skill.