# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute a product delivery workflow requiring six core outputs (`form_core`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) and use the `deliver` tool once all acceptance criteria are met.

## Possible Strategies
Follow the observed sequence from dependency-w08-r09: calibrate-bench → form-core → shape-joint → assemble-unit → tune-unit → package-unit, ensuring all prerequisites are met before proceeding. Reuse the `calibrate-bench` skill as a foundational prerequisite for dependent operations.

## Retrieved Lessons
- **dependency-w08-r09**: Confirmed that six outputs (`form_core`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) are required for delivery. Independent steps like `calibrate_bench` and `tune_unit` may be reordered if dependencies are met.
- **dependency-w08-r08**: Demonstrated that `calibrate_bench` must be completed before `form_core`, `tune_unit`, or `assemble_unit`.
- **calibrate-bench**: Establishes that `calibrate_bench` is a foundational prerequisite for core formation, tuning, and packaging.

## Execution Checklist
1. **Verify Starting Stock**: Confirm no prior outputs exist (`starting_stock` states "No listed processing operation has been performed").
2. **Calibrate Bench**: Run `calibrate_bench` to produce `output:calibrate_bench` (prerequisite for later steps).
3. **Form Core**: Execute `form_core` to produce `output:form_core`.
4. **Shape Joint**: Run `shape_joint` to produce `output:shape_joint`.
5. **Assemble Unit**: Execute `assemble_unit` to produce `output:assemble_unit`.
6. **Tune Unit**: Run `tune_unit` to produce `output:tune_unit` (requires `calibrate_bench`).
7. **Package Unit**: Execute `package_unit` to produce `output:package_unit` (requires `calibrate_bench`).
8. **Inspect**: Use `inspect` to confirm all six outputs are present in `available_outputs`.
9. **Deliver**: Submit via `deliver` once all required outputs are confirmed.

## Cautions
- Repeating completed operations (e.g., `calibrate_bench`) will permanently scrap the workpiece.
- Ensure `calibrate_bench` is completed before `tune_unit` and `package_unit`.
- Work units must be sufficient for all steps (24 units available; 6 steps × 1 unit each = 6 units used).
- Avoid redundant processing if `starting_stock` already contains required outputs (not the case here).

Current observations and environment feedback always override this skill.