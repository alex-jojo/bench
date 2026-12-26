# Product Delivery Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A sequential processing workflow to assemble, tune, and package a product using pre-supplied core and joint components, followed by delivery.

## Possible Strategies
1. Use pre-existing **treated_core** and **formed_core** to assemble the unit.
2. Calibrate the bench before tuning the assembled unit.
3. Package the tuned unit and submit for delivery.

## Retrieved Lessons
- **product-delivery-process**: Execute tools in order to generate required outputs.
- **sequential-processing-workflow**: Ensure each step depends on the previous one to avoid irreversible failure.

## Execution Checklist
1. **Assemble Unit**: Run `assemble_unit` using `formed_core` and `shaped_joint` (both pre-supplied).
2. **Calibrate Bench**: Run `calibrate_bench` to prepare for tuning.
3. **Tune Unit**: Run `tune_unit` after assembling the unit.
4. **Package Unit**: Run `package_unit` after tuning the unit.
5. **Deliver**: Use `deliver` only after all outputs are confirmed via `inspect`.

## Cautions
- Ensure `assemble_unit` is executed before `tune_unit` and `package_unit`.
- Limited work units (24) require optimal step ordering to avoid resource exhaustion.
- Missing prerequisites (e.g., uncalibrated bench) will end the work order permanently.
- Inspect after each step to confirm outputs before proceeding.

Current observations and environment feedback always override this skill.