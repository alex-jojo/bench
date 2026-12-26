# Calibrate Bench Directly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:calibrate_bench` output directly when the workpiece already contains the treated core and activated joint in starting stock, with no additional prerequisites required.

## Possible Strategies
1. Directly execute the `calibrate_bench` tool to generate the required output.
2. Confirm the output is available via inspection.
3. Submit the completed output using `finish_work_order`.

## Retrieved Lessons
- **calibrate-bench**: Calibration can be executed independently without prior processing steps when the target is to directly produce `output:calibrate_bench`.
- **dependency-w08-r20**: If the target output is already present in starting stock, no processing is required, and submission should be used immediately. This principle applies inversely here: since the target is not preloaded, we execute the minimal required step (calibration) and submit.

## Execution Checklist
1. Verify that the treated core and activated joint are present in starting stock (as per task instruction).
2. Run the `calibrate_bench` tool to produce `output:calibrate_bench` (costs 1 work unit and 1 call).
3. Use the `inspect` tool to confirm `output:calibrate_bench` is available in `available_outputs`.
4. Submit the result using `finish_work_order` (costs 0 calls).

## Cautions
- Ensure no hidden prerequisites exist for `calibrate_bench` (tool description indicates none are required).
- Confirm the workpiece has sufficient work units (1 required for calibration; 24 available).
- Use `finish_work_order` as the submission tool, as specified in the task context.

Current observations and environment feedback always override this skill.