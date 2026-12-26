# Produce Tuning-Station Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:tune_unit` (tuning-station output) by completing required processing steps with available starting stock.

## Possible Strategies
1. Verify `output:treat_core` and `output:form_core` are available from starting_stock.
2. Execute `activate_joint`, `shape_joint`, and `calibrate_bench` to generate required intermediate outputs.
3. Run `tune_unit` to produce the target output.
4. Submit the completed product using `finish_work_order`.

## Retrieved Lessons
- **treat-core-operation**: Confirms `output:treat_core` is a required input, already present in starting_stock.
- **dependency-w09-r07**: Demonstrates the sequence of steps required for tuning, including joint activation, shaping, and bench calibration.
- **dependency-w09-r15**: Highlights the dependency chain for tuning, ensuring all prerequisites are fulfilled before executing `tune_unit`.

## Execution Checklist
- **Verify starting stock**: Confirm `output:treat_core` and `output:form_core` are available (already present).
- **Run `activate_joint`**: Produce `output:activate_joint` (costs 1 work unit).
- **Run `shape_joint`**: Produce `output:shape_joint` (costs 1 work unit).
- **Run `calibrate_bench`**: Produce `output:calibrate_bench` (costs 1 work unit).
- **Run `tune_unit`**: Use all completed outputs to generate `output:tune_unit` (costs 1 work unit).
- **Submit via `finish_work_order`**: Finalize the work order after successful tuning.

## Cautions
- Ensure all prerequisites (`activate_joint`, `shape_joint`, `calibrate_bench`) are completed before attempting `tune_unit`.
- Verify remaining work units (24) are sufficient for all steps (4 units used, 20 remaining).
- Do not skip intermediate steps; missing outputs will cause `tune_unit` to fail.
- Use `inspect` to confirm outputs are in `available_outputs` before proceeding.