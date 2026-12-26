# Tuning-Station Output Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Production of the tuning-station output (output:tune_unit) when required prerequisites are already present in the starting stock.

## Possible Strategies
Based on retrieved skills, the sequence requires executing `calibrate_bench` (if not already present) before `tune_unit`, as confirmed by dependency-w05-r07. Direct execution of `tune_unit` is valid only when all prerequisites (including `calibrate_bench`) are satisfied.

## Retrieved Lessons
- **dependency-w05-r07**: Confirms that `tune_unit` requires prior execution of `calibrate_bench` when intermediate outputs are not pre-supplied. 
- **dependency-w05-r01**: Demonstrates handling of pre-existing components without redundant processing.
- **dependency-w05-r14**: Highlights the importance of verifying prerequisite status before executing downstream operations.

## Execution Checklist
1. **Verify `calibrate_bench` status**: Use `inspect` to confirm if `output:calibrate_bench` is already present in starting_stock. If missing, execute `calibrate_bench` (costs 1 work unit).
2. **Execute `tune_unit`**: Run the tuning station to produce `output:tune_unit` (costs 1 work unit).
3. **Submit completion**: Use `finish_work_order` to submit the workpiece once `output:tune_unit` is available (no work unit cost).

## Cautions
- Ensure `calibrate_bench` is completed before `tune_unit` to avoid irreversible workpiece failure.
- Confirm sufficient work units (currently 24) for both `calibrate_bench` and `tune_unit`.
- Do not repeat operations that would scrap the workpiece (e.g., re-running `calibrate_bench` if already completed).
- If `output:tune_unit` is already present in starting_stock, skip to submission.

Current observations and environment feedback always override this skill.