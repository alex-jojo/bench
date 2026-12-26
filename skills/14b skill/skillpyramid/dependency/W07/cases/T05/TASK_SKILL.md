# Calibrate Bench for Target Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Fixture calibration to achieve the required output:calibrate_bench.

## Possible Strategies
Execute the calibrate_bench tool directly if starting_stock contains necessary prerequisites (treated core and activated joint outputs). Verify output availability via inspection before and after calibration.

## Retrieved Lessons
- **dependency-w07-r06** confirms calibrate_bench produces the target output when inputs are implicitly satisfied by starting_stock (treated core and activated joint outputs are already present).
- **dependency-w07-r01** and **dependency-w07-r03** confirm starting_stock components (treated core, activated joint) are already present and do not require additional processing.

## Execution Checklist
1. **Inspect** to verify available_outputs and confirm output:calibrate_bench is not already present.
2. **Execute calibrate_bench** (costs 1 work unit, 1 call) to generate the target output.
3. **Inspect again** to confirm output:calibrate_bench is available in available_outputs.
4. **Submit via finish_work_order** when the target output is confirmed.

## Cautions
- Ensure calibrate_bench has no unlisted prerequisites beyond starting_stock (treated core, activated joint). If calibration fails, investigate missing dependencies.
- Avoid redundant processing of already-present components (treated core, activated joint).
- Monitor work_units to prevent exhaustion during calibration (current work_units: 24, required: 1).

Current observations and environment feedback always override this skill.