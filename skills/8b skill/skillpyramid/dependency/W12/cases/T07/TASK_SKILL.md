# Produce Calibrated Fixture Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the calibrated fixture output (`output:calibrate_bench`) by directly applying the `calibrate_bench` tool when its required input (`output:activate_joint`) is already present in starting stock.

## Possible Strategies
1. Confirm `output:activate_joint` is available from starting stock
2. Execute `calibrate_bench` processing tool
3. Submit the completed output via `finish_work_order`

## Retrieved Lessons
- **direct-tool-application**: Apply tools directly when inputs are confirmed available
- **dependency-w12-r06**: Use direct tool applications for calibrated fixture production when activation and shaping dependencies are met

## Execution Checklist
- **Verify Input Availability**: Confirm `output:activate_joint` is present in starting stock
- **Execute Calibration**: Run `calibrate_bench` tool to produce `output:calibrate_bench`
- **Submit Output**: Use `finish_work_order` to submit the completed calibrated fixture output

## Cautions
- Assumes `output:activate_joint` is sufficient input for `calibrate_bench` (no additional shaping required)
- No other processing steps are needed due to starting stock availability
- Ensure no missing prerequisites that could invalidate the calibration output

Current observations and environment feedback always override this skill.