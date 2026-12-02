# Product Delivery Workflow with Core Treatment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product by sequentially executing core formation, joint shaping, unit assembly, calibration, tuning, packaging, and final delivery using the existing treated core stock.

## Possible Strategies
1. Confirm treated core availability from starting stock
2. Execute core formation (form_core) and joint shaping (shape_joint)
3. Assemble unit with formed core and shaped joint
4. Calibrate bench for assembly precision
5. Tune unit for quality assurance
6. Package final product using packaging-station
7. Submit for delivery via deliver tool

## Retrieved Lessons
- Leverage existing treated_core stock to avoid redundant treatment
- Sequence core formation (form_core) and joint shaping (shape_joint) before assembly
- Require calibration (calibrate_bench) and tuning (tune_unit) for quality
- Mandatory packaging (package_unit) before delivery

## Execution Checklist
- [ ] Inspect available_outputs to confirm `output:treat_core` is present (starting stock)
- [ ] Run `form_core` to produce `output:form_core`
- [ ] Run `shape_joint` to produce `output:shape_joint`
- [ ] Run `assemble_unit` with `output:form_core` and `output:shape_joint`
- [ ] Run `calibrate_bench` to produce `output:calibrate_bench`
- [ ] Run `tune_unit` to produce `output:tune_unit`
- [ ] Run `package_unit` to produce `output:package_unit`
- [ ] Inspect available_outputs to confirm all required outputs are present
- [ ] Submit via `deliver` to complete the work order

## Cautions
- Ensure all processing steps are completed before delivery
- Do not repeat any completed operation (e.g., `form_core` or `package_unit`)
- Missing prerequisites will cause permanent workpiece failure
- Verify each output is in `available_outputs` before proceeding
- Remaining work_units must be sufficient for all operations
Current observations and environment feedback always override this skill.