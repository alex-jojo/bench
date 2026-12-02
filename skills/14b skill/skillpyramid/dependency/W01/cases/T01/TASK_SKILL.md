# Calibrated Fixture Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Single-step output generation for the calibrated fixture output (output:calibrate_bench) when the treated core is pre-present in starting_stock.

## Possible Strategies
Direct execution of the calibrate_bench tool is sufficient since the required input (treated core) is already available in starting_stock, as confirmed by dependency-w01-r06. No intermediate steps are required.

## Retrieved Lessons
- **dependency-w01-r06** ("Provisional Skill: Calibrate Fixture for Required Output") confirms that calibrate_bench is both necessary and sufficient for this task when the treated core is pre-present.
- **dependency-w01-r18** ("Core Treatment and Calibration Are Necessary But Insufficient...") reinforces that calibration is a required step for fixture-related outputs.

## Execution Checklist
1. Verify that "output:treat_core" is present in starting_stock (already confirmed in initial observation)
2. Execute `calibrate_bench` tool to produce "output:calibrate_bench"
3. Use `finish_work_order` to submit the completed work order

## Cautions
- Ensure no hidden dependencies exist for calibrate_bench beyond the treated core (not indicated in this context)
- Verify that output:calibrate_bench meets acceptance rules (no additional checks required per available evidence)
- Avoid repeating operations (single-use processing rule applies)

Current observations and environment feedback always override this skill.