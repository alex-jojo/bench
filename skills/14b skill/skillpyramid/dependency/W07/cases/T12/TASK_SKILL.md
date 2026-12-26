# Calibrate Bench for Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Direct-output-generation for the calibrated fixture output (output:calibrate_bench) when prerequisite components are already present in starting_stock.

## Possible Strategies
Execute `calibrate_bench` directly since the required output is not in starting_stock and no other prerequisites are indicated by the task context. Leverage existing components (formed core, shaped joint, activated joint, treated core) as implicit prerequisites.

## Retrieved Lessons
- **dependency-w07-r06** ("Calibrate Fixture for Target Output") confirms `calibrate_bench` directly produces the required output when inputs are available.
- **dependency-w07-r01** and **dependency-w07-r03** validate that core and joint outputs are already complete in starting_stock, satisfying implicit prerequisites.

## Execution Checklist
1. Use `inspect` to confirm `output:calibrate_bench` is not already present in available_outputs.
2. Execute `calibrate_bench` (costs 1 work unit, 1 call).
3. Use `inspect` again to verify `output:calibrate_bench` is now available.
4. Submit via `finish_work_order` (costs 0 work units, 1 call).

## Cautions
- Ensure work_units ≥ 1 before executing `calibrate_bench` (current value: 24).
- Verify no missing prerequisites (e.g., unlisted components in starting_stock).
- Do not repeat `calibrate_bench` after success, as it would scrap the workpiece.

Current observations and environment feedback always override this skill.