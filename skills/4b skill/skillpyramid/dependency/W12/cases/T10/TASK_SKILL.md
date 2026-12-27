# Sequential Processing for Product Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute a stepwise processing sequence to produce a qualified product, ensuring all required outputs are generated in the correct order and submitted for delivery.

## Possible Strategies
1. Start with core preparation (`form_core`) using the pre-supplied `treated_core` from starting stock.
2. Assemble components (`assemble_unit`) using the output of `form_core`.
3. Shape and activate joints (`shape_joint`, `activate_joint`).
4. Calibrate and tune (`calibrate_bench`, `tune_unit`).
5. Package the final product (`package_unit`).
6. Submit for delivery using `deliver` when all outputs are validated.

## Retrieved Lessons
- **sequential-processing-for-product-delivery**: Emphasizes fixed-order processing with prerequisite checks.
- **dependency-w12-r02**: Confirms `form_core` is required when `treated_core` is available.
- **dependency-w12-r08**: Validates that `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, and `package_unit` are critical steps in the sequence.

## Execution Checklist
1. **Validate Starting Stock**: Confirm `treated_core` is available (already present).
2. **Run `form_core`**: Generate `formed_core` using `treated_core`.
3. **Run `assemble_unit`**: Use `formed_core` to create `assemble_unit`.
4. **Run `shape_joint`**: Generate `shape_joint` output.
5. **Run `activate_joint`**: Produce `activate_joint` output.
6. **Run `calibrate_bench`**: Generate `calibrate_bench` output.
7. **Run `tune_unit`**: Create `tune_unit` output.
8. **Run `package_unit`**: Package the product using `package_unit`.
9. **Submit for Delivery**: Use `deliver` only when all outputs (`form_core`, `assemble_unit`, `shape_joint`, `activate_joint`, `calibrate_bench`, `tune_unit`, `package_unit`) are present in `available_outputs`.

## Cautions
- **Prerequisite Checks**: Missing outputs (e.g., `form_core` before `assemble_unit`) permanently invalidates the workpiece.
- **Order Sensitivity**: Reordering steps (e.g., `calibrate_bench` before `assemble_unit`) may cause failure unless explicitly supported by rules.
- **Resource Constraints**: Ensure sufficient work units are available for each step; insufficient units prevent processing.
- **Final Submission**: Use `deliver` only when all required outputs are validated via `inspect` or confirmed through `available_outputs`.

Current observations and environment feedback always override this skill.