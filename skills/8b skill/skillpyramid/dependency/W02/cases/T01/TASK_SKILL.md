# Produce Calibrated Fixture Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the calibrated fixture output (`output:calibrate_bench`) directly when the treated core is available in starting stock.

## Possible Strategies
1. Confirm the treated core is present in starting stock (as stated in task instruction)
2. Execute the `calibrate_bench` tool to generate the required output
3. Submit the result using the `finish_work_order` tool

## Retrieved Lessons
- **dependency-w02-r06**: The `calibrate_bench` tool must be executed directly to produce `output:calibrate_bench` when it's the target output. This was validated in the trajectory where `calibrate_bench` was applied and accepted.
- **dependency-w02-r01**: While `treat_core` can be processed directly from starting stock, this task specifically requires `calibrate_bench` which is a separate tool with its own execution rule.
- **dependency-w02-r19**: Although product-nova acceptance requires multiple outputs, this task only requires the single output `output:calibrate_bench`, so no additional steps are needed.

## Execution Checklist
1. **Confirm starting stock**: Verify "treated core output is already present" (as stated in task instruction)
2. **Execute `calibrate_bench`**: Run the fixture calibration station to produce `output:calibrate_bench`
3. **Submit result**: Use `finish_work_order` to submit the calibrated fixture output for acceptance

## Cautions
- This skill assumes `calibrate_bench` requires only the treated core from starting stock; verify tool prerequisites before execution
- Do not attempt to use `inspect` before `calibrate_bench` as it's not required for this specific target
- Ensure no other processing steps (like `form_core` or `shape_joint`) are performed unnecessarily as they are unrelated to the target output

Current observations and environment feedback always override this skill.