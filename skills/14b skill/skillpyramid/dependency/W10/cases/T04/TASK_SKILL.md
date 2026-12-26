# Tuning-Station Output Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Product-assembly task to produce the tuning-station output (output:tune_unit) using available starting stock and minimal processing steps.

## Possible Strategies
Execute the sequence: shape_joint → calibrate_bench → tune_unit, leveraging pre-existing activate_joint and treat_core in starting_stock. Submit via finish_work_order after successful processing.

## Retrieved Lessons
- dependency-w10-r07: Confirmed that activate_joint → shape_joint → calibrate_bench → tune_unit is a valid sequence for producing output:tune_unit.
- dependency-w10-r16: Highlighted that missing prerequisites (like calibrate_bench) can prevent tune_unit execution even with partial processing.
- dependency-w10-r06: Demonstrated that calibrate_bench is required for final submission validation.

## Execution Checklist
1. Confirm starting_stock contains activate_joint (already present).
2. Execute shape_joint to produce output:shape_joint.
3. Execute calibrate_bench to produce output:calibrate_bench.
4. Execute tune_unit to produce output:tune_unit.
5. Use inspect to verify all required outputs are available.
6. Submit via finish_work_order when target is met.

## Cautions
- Ensure calibrate_bench is executed before tune_unit to avoid missing_prerequisite errors.
- Do not repeat operations already completed (e.g., treat_core, activate_joint).
- Verify work_units (24 available) and remaining_calls (32) are sufficient for the planned steps.
- If inspection reveals missing outputs, re-evaluate dependencies before resubmitting.

Current observations and environment feedback always override this skill.