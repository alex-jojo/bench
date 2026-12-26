# Calibrated Fixture Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Single-step output generation for the calibrated fixture output (output:calibrate_bench) when the activated joint output is pre-existing in starting stock.

## Possible Strategies
Directly execute the calibrate_bench tool since the required output is achievable with the pre-existing activated joint output and no additional prerequisites are indicated. Confirm output availability via inspection before submission.

## Retrieved Lessons
- **dependency-w02-r06**: Confirms that calibrate_bench directly produces the required output and finish_work_order is the correct submission tool. Inspection validates output availability.
- **dependency-w02-r03**: Establishes that activated_joint is already present in starting_stock, eliminating the need for prior processing steps.

## Execution Checklist
1. Confirm activated_joint is present in starting_stock (already verified by task context)
2. Execute `calibrate_bench` to produce output:calibrate_bench
3. Use `inspect` to verify output:calibrate_bench is available in available_outputs
4. Submit using `finish_work_order` when output:calibrate_bench is confirmed

## Cautions
- Ensure no missing prerequisites for calibrate_bench (none required based on task context)
- Avoid redundant processing that would consume work units (do not repeat calibrate_bench or inspect unnecessarily)
- Verify submission tool matches the required output type (use finish_work_order, not deliver)

Current observations and environment feedback always override this skill.