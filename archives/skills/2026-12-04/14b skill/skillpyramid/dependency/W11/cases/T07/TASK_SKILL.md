# Calibrate Fixture with Prerequisite Validation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Calibration-production task to generate `output:calibrate_bench` by validating prerequisites and executing the calibration step.

## Possible Strategies
1. Validate processing prerequisites using shared validation skill
2. Execute `calibrate_bench` if prerequisites are met
3. Confirm output availability through inspection
4. Submit via `finish_work_order` when target is achieved

## Retrieved Lessons
- **dependency-w11-r06**: Ensures prerequisite validation before executing `calibrate_bench` to prevent irreversible failures
- **validate-processing-prerequisites**: Confirms no missing inputs for processing steps and prevents redundant operations
- **dependency-w11-r20**: Provides submission logic when target output is achieved

## Execution Checklist
1. Use `inspect` to confirm `available_outputs` contains `output:activate_joint` from starting_stock
2. [reuse skill: validate-processing-prerequisites] to confirm no missing inputs for `calibrate_bench`
3. Execute `calibrate_bench` to produce `output:calibrate_bench`
4. Use `inspect` to verify `output:calibrate_bench` is available in `available_outputs`
5. Submit via `finish_work_order` when target is confirmed

## Cautions
- Avoid executing `calibrate_bench` without prerequisite validation
- Do not repeat completed operations (e.g., `activate_joint` is already present)
- Ensure `output:calibrate_bench` is explicitly confirmed before submission
- Use `inspect` to verify state after each operation

Current observations and environment feedback always override this skill.