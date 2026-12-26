# Produce Tuning-Station Output Directly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `output:tune_unit` by directly executing the tuning station tool when the activated joint is present in starting stock and no additional dependencies are required.

## Possible Strategies
1. Confirm `output:activate_joint` is available from starting stock
2. Execute `tune_unit` tool directly to produce `output:tune_unit`
3. Submit using `finish_work_order` for local acceptance

## Retrieved Lessons
- **direct-tool-execution**: Execute tools directly when inputs are met (e.g., `tune_unit` with `output:activate_joint` available)
- **dependency-w12-r15**: Ensure calibration prerequisite is met before tuning (but this is not required here as starting stock lacks `calibrate_bench`)

## Execution Checklist
- **Confirm**: `output:activate_joint` is present in starting_stock
- **Execute**: `tune_unit` to produce `output:tune_unit`
- **Verify**: Inspect to confirm `output:tune_unit` is available
- **Submit**: Use `finish_work_order` to complete the work order

## Cautions
- Assumes no hidden dependencies beyond `output:activate_joint`
- May fail if `tune_unit` requires additional inputs not in starting stock
- Requires `output:activate_joint` to be explicitly present in starting_stock
Current observations and environment feedback always override this skill.