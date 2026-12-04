# Product Delivery Sequence with Prerequisite Validation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Product-assembly-and-delivery workflow requiring sequential processing of core components, joints, and packaging with prerequisite validation.

## Possible Strategies
Sequence core formation, treatment, joint shaping/activation, unit assembly, tuning, packaging, and delivery while validating prerequisites and resource constraints.

## Retrieved Lessons
- **dependency-w05-r19**: Prerequisite validation for processing operations must occur before executing core steps like `treat_core` and `form_core`.
- **dependency-w05-r08**: Delivery requires completing `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, and `package_unit` in sequence.
- **dependency-w05-r10**: Core operations must follow a validated dependency order (`form_core` → `treat_core` → `shape_joint` → `calibrate_bench` → `assemble_unit` → `tune_unit` → `package_unit`).

## Execution Checklist
1. **Validate prerequisites** using the `inspect` tool to confirm starting_stock contains no prior outputs and all required resources are available.
2. **Form core**: Execute `form_core` to produce `output:form_core` (costs 1 work unit).
3. **Treat core**: Execute `treat_core` to produce `output:treat_core` (requires `output:form_core`, costs 1 work unit).
4. **Shape joint**: Execute `shape_joint` to produce `output:shape_joint` (costs 1 work unit).
5. **Calibrate bench**: Execute `calibrate_bench` to produce `output:calibrate_bench` (costs 1 work unit).
6. **Assemble unit**: Execute `assemble_unit` to produce `output:assemble_unit` (requires prior outputs, costs 1 work unit).
7. **Tune unit**: Execute `tune_unit` to produce `output:tune_unit` (costs 1 work unit).
8. **Package unit**: Execute `package_unit` to produce `output:package_unit` (requires all prior outputs, costs 1 work unit).
9. **Inspect**: Use `inspect` to confirm all required outputs are present in `available_outputs` and no processing errors occurred.
10. **Deliver**: Submit via `deliver` tool to complete the work order (costs 0 work units).

## Cautions
- Repeating any processing step (e.g., re-running `form_core`) will permanently scrap the workpiece and end the order.
- Resource constraints (24 work units) require strict sequencing; avoid redundant operations.
- Inspection must confirm all prerequisites are satisfied before using `deliver` to avoid submission rejection.
- The `finish_work_order` tool is not applicable here; use `deliver` as specified in the submission tool.

Current observations and environment feedback always override this skill.