# Produce Calibrated Fixture Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the calibrated fixture output (`output:calibrate_bench`) directly from the pre-existing activated joint in starting stock.

## Possible Strategies
1. Confirm `output:activate_joint` is available via inspection
2. Execute `calibrate_bench` tool directly using the activated joint as input
3. Submit the completed output using `finish_work_order`

## Retrieved Lessons
- **dependency-w02-r06**: Direct calibration is required for `output:calibrate_bench` without intermediate steps
- **dependency-w02-r03**: Local orders require only the named output, confirmed by successful submission of `output:calibrate_bench`
- **dependency-w02-r04**: Activated joint can be used as a direct input for calibration, eliminating need for shape_joint or other preprocessing

## Execution Checklist
1. **Confirm activated joint availability** - Use `inspect` to verify `output:activate_joint` is in starting_stock
2. **Calibrate bench** - Execute `calibrate_bench` (requires 1 work unit, consumes 1 call)
3. **Verify output** - Check `available_outputs` confirms `output:calibrate_bench` is produced
4. **Submit work order** - Use `finish_work_order` (consumes 1 call, no work units needed)

## Cautions
- No additional prerequisites are required beyond the activated joint
- Ensure no other processing steps (e.g., core-forming, assembly) are mistakenly added
- Confirm `calibrate_bench` is the only tool needed for this target output

Current observations and environment feedback always override this skill.