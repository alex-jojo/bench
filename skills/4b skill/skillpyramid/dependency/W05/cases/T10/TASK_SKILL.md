# Product Delivery Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A structured workflow for assembling a qualified product via sequential processing of core and joint operations, followed by calibration, tuning, and packaging to meet product acceptance criteria.

## Possible Strategies
Start with the pre-existing treated core, sequence joint shaping/activation, assemble unit, tune, package, then deliver. Follow the required output dependencies to ensure all acceptance rules are met.

## Retrieved Lessons
- **hierarchical-sequential-core-joint-assembly**: Core/joint sequence (treat_core → form_core → shape_joint → activate_joint → assemble_unit → calibrate_bench → tune_unit → package_unit)
- **sequential-product-assembly**: Assembly and packaging flow (assemble_unit → calibrate_bench → tune_unit → package_unit → deliver)

## Execution Checklist
1. **Form Core**: Run `form_core` to shape the treated core into a formed core (requires `treat_core` from starting stock).
2. **Shape Joint**: Use `shape_joint` to create the shaped joint (requires `treat_core` from starting stock).
3. **Activate Joint**: Run `activate_joint` to produce the activated joint (requires `shape_joint` output).
4. **Assemble Unit**: Execute `assemble_unit` to combine core and joint components (requires `form_core` and `activate_joint`).
5. **Calibrate Bench**: Perform `calibrate_bench` to ensure dimensional accuracy (requires `assemble_unit` output).
6. **Tune Unit**: Run `tune_unit` to finalize product performance (requires `calibrate_bench` output).
7. **Package Unit**: Complete `package_unit` to prepare the product for delivery (requires `tune_unit` output).
8. **Deliver**: Submit the product via `deliver` once all outputs are confirmed in `available_outputs`.

## Cautions
- Do not repeat operations or skip steps, as this invalidates the workpiece.
- Ensure all required outputs (`form_core`, `shape_joint`, `activate_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) are present in `available_outputs` before submission.
- Monitor work units (start with 24) and remaining calls (start with 32) to avoid resource exhaustion.
- Use `inspect` to verify available outputs and remaining resources after each step.
- If any step fails due to missing prerequisites, the workpiece is scrapped and the order ends.

Current observations and environment feedback always override this skill.