# Product Assembly and Delivery Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product by sequentially processing core and joint components, calibrating fixtures, tuning the unit, and packaging it for delivery.

## Possible Strategies
Follow the structured sequential processing chain for product assembly, ensuring all required outputs are generated in order: shape_joint → calibrate_bench → assemble_unit → tune_unit → package_unit → deliver.

## Retrieved Lessons
- **product-assembly-pattern**: Sequential processing of core (form_core, treat_core), joint (activate_joint, shape_joint), and calibration (calibrate_bench) steps.
- **structured-sequential-product-assembly**: Required outputs must be present in available_outputs for delivery. Independent operations (e.g., calibrate_bench, tune_unit) may be reordered legally if dependencies are met.

## Execution Checklist
1. **Shape Joint**: Run `shape_joint` to generate the shaped joint output (required for assembly).
2. **Calibrate Bench**: Run `calibrate_bench` to ensure precision in subsequent steps.
3. **Assemble Unit**: Run `assemble_unit` to integrate core and joint outputs.
4. **Tune Unit**: Run `tune_unit` to meet quality specifications.
5. **Package Unit**: Run `package_unit` to prepare the product for delivery.
6. **Deliver**: Submit the packaged product via `deliver` when all required outputs are present.

## Cautions
- Ensure `shape_joint` is completed before `calibrate_bench` to avoid missing prerequisites.
- Monitor work units (start with 24) and remaining calls (start with 32) to avoid resource exhaustion.
- If any step fails or is skipped, the workpiece is scrapped, and the order ends.
- The starting stock includes `form_core`, `treat_core`, and `activate_joint`, but `shape_joint` must be explicitly performed.
- `calibrate_bench` is critical for quality control and must be included in the sequence.