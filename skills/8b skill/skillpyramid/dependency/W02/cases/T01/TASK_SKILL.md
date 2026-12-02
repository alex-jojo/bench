# Produce Calibrated Fixture Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the calibrated fixture output (`output:calibrate_bench`) directly when the treated core is available in starting stock, using sequential prerequisite validation to ensure proper workflow.

## Possible Strategies
1. Validate that `output:treat_core` is present in starting stock (confirmed by task instruction)
2. Execute `calibrate_bench` directly as the sole required processing step
3. Inspect available_outputs to confirm calibrated fixture availability
4. Submit via `finish_work_order` when target output is achieved

## Retrieved Lessons
- **dependency-w02-r06**: Direct calibration output production with prerequisite validation confirms that `calibrate_bench` can be executed directly when prerequisites are met. This avoids unnecessary steps like core formation or joint shaping.
- **dependency-w02-r02**: Core formation is skipped since `output:treat_core` is already present in starting stock, aligning with the task's constraint that all other processing has not been performed.
- **dependency-w02-r15**: Calibration is a critical prerequisite for assembly, but this task only requires calibration itself, not subsequent steps.

## Execution Checklist
- **Confirm treated core availability**: Verify `output:treat_core` is present in starting stock (task instruction confirms this)
- **Execute calibration**: Run `calibrate_bench` tool to produce `output:calibrate_bench`
- **Inspect outputs**: Use `inspect` to confirm `output:calibrate_bench` is available in `available_outputs`
- **Submit result**: Use `finish_work_order` to submit the calibrated fixture output when all requirements are met

## Cautions
- **No redundant processing**: Ensure no additional steps (e.g., core formation, joint shaping) are executed as they are irrelevant to this task
- **Prerequisite validation**: Confirm `output:treat_core` is present before executing `calibrate_bench` to avoid missing_processing_prerequisite errors
- **Submission alignment**: Use `finish_work_order` instead of `deliver` since this is a local order requiring only `output:calibrate_bench`

Current observations and environment feedback always override this skill.