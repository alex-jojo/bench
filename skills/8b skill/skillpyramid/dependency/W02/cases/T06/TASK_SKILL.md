# Produce Calibrated Fixture Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:calibrate_bench` calibrated fixture output directly from the available `output:activate_joint` in starting stock, using prerequisite validation and optimal submission.

## Possible Strategies
1. Validate prerequisites using `inspect` to confirm `output:activate_joint` is available
2. Execute `calibrate_bench` directly as the sole required processing step
3. Verify calibration output availability via inspection
4. Submit completed output using `finish_work_order`

## Retrieved Lessons
- **Prerequisite Validation**: Use `inspect` to confirm `output:activate_joint` is present before calibration (from dependency-w02-r06)
- **Direct Calibration**: Execute `calibrate_bench` without intermediate steps when `output:activate_joint` is available (from dependency-w02-r06)
- **Submission Protocol**: Use `finish_work_order` for local orders requiring single output (from dependency-w02-r06)

## Execution Checklist
- **Verify Prerequisites**: Run `inspect` to confirm `output:activate_joint` is in available_outputs
- **Calibrate Fixture**: Execute `calibrate_bench` tool (consumes 1 work unit)
- **Confirm Output**: Run `inspect` to verify `output:calibrate_bench` is now available
- **Submit Output**: Use `finish_work_order` to submit calibrated fixture (costs 0 work units)

## Cautions
- Requires `output:activate_joint` to be present in starting_stock (assumed true per task instruction)
- Ensure `calibrate_bench` tool is available in current action_space
- Submission via `finish_work_order` is required for local orders; use `deliver` for product orders
- Verify remaining_calls > 0 before submission to avoid premature termination

Current observations and environment feedback always override this skill.