# Calibrated Fixture Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Direct-output-generation for fixture calibration when treated core is already present in starting stock

## Possible Strategies
Execute the calibrate_bench tool directly since the required input (treated core) is already present in starting stock, then submit the result.

## Retrieved Lessons
- dependency-w01-r01: Confirms that when a target output is present in starting stock, direct tool execution is valid
- direct-tool-execution: Validates that calibrate_bench can be used directly without prerequisites when conditions are met

## Execution Checklist
1. Verify treated core output is available in starting stock (already confirmed in task instruction)
2. Execute calibrate_bench tool (requires 1 work unit, 24 available)
3. Inspect to confirm output:calibrate_bench is available in available_outputs
4. Submit via finish_work_order when output is complete

## Cautions
- Ensure no hidden dependencies exist for calibrate_bench that aren't documented in the tool description
- Verify work_units are sufficient for the operation (24 available, 1 required)
- Repeating the operation will scrap the workpiece

Current observations and environment feedback always override this skill.