# Produce Tuning-Station Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:tune_unit` by sequentially applying required tools when inputs are available in starting stock, then submit for acceptance.

## Possible Strategies
1. Confirm `output:treat_core` and `output:form_core` are in starting_stock via inspection
2. Execute `calibrate_bench` to prepare tuning station (prerequisite for `tune_unit`)
3. Run `tune_unit` using required inputs
4. Submit via `finish_work_order` for local completion

## Retrieved Lessons
- **dependency-w10-r16**: Requires `calibrate_bench` before `tune_unit` for proper operation
- **direct-tool-application**: Apply tools directly when inputs are confirmed in starting_stock
- **dependency-w10-r02**: `form_core` is already present in starting_stock and valid for direct use

## Execution Checklist
1. **Inspect** to confirm `output:treat_core` and `output:form_core` are in starting_stock
2. **Run calibrate_bench** (required prerequisite for tuning station operation)
3. **Run tune_unit** (uses `form_core` and calibrated fixture from previous step)
4. **Submit** via `finish_work_order` to complete local work order

## Cautions
- Ensure `calibrate_bench` is completed before `tune_unit` (single-use constraint)
- Verify `work_units` (24 available) are sufficient for all operations
- Do not skip `calibrate_bench` even if tuning station appears ready
- Only use `finish_work_order` for local targets; `deliver` is for product/delivery orders

Current observations and environment feedback always override this skill.