# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Manufacture a qualified product by sequentially executing core treatment, formation, joint shaping, unit assembly, calibration, tuning, packaging, and final delivery, leveraging pre-existing outputs and required processing steps.

## Possible Strategies
1. **Treat Core**: Use `treat_core` to process the core (pre-supplied `output:activate_joint` is already present, but `treat_core` is required for core formation).
2. **Form Core**: Execute `form_core` after `treat_core` is completed.
3. **Shape Joint**: Run `shape_joint` after `output:activate_joint` is available (pre-supplied).
4. **Assemble Unit**: Complete `assemble_unit` after `form_core` and `shape_joint` are processed.
5. **Calibrate Bench**: Execute `calibrate_bench` following assembly.
6. **Tune Unit**: Run `tune_unit` after calibration and assembly.
7. **Package Unit**: Use `package_unit` to finalize the product.
8. **Deliver**: Submit via `deliver` when all required outputs are present.

## Retrieved Lessons
- **product-manufacturing-process-workflow**: Sequential processing steps for core treatment, formation, joint shaping, assembly, calibration, tuning, and packaging.
- **dependency-w08-r09**: Leverage pre-existing `output:activate_joint` and required outputs (`form_core`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`).
- **dependency-w08-r10**: Target-oriented processing ensures all outputs meet delivery requirements.

## Execution Checklist
1. **Treat Core**: Run `treat_core` (requires no prerequisites, as `output:activate_joint` is pre-supplied).
2. **Form Core**: Run `form_core` after `treat_core` is completed.
3. **Shape Joint**: Run `shape_joint` (requires `output:activate_joint` from starting stock).
4. **Assemble Unit**: Run `assemble_unit` after `form_core` and `shape_joint` are processed.
5. **Calibrate Bench**: Run `calibrate_bench` after assembly.
6. **Tune Unit**: Run `tune_unit` after calibration.
7. **Package Unit**: Run `package_unit` after tuning.
8. **Deliver**: Run `deliver` only when all required outputs (`form_core`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) are present in `available_outputs`.

## Cautions
- **Work Unit Allocation**: Each processing step (e.g., `treat_core`, `form_core`) consumes 1 work unit. Prioritize critical steps to avoid resource exhaustion.
- **No Redundancy**: Do not reprocess already completed outputs (e.g., `treat_core`).
- **Dependency Chain**: Ensure each step follows its prerequisite (e.g., `form_core` requires `treat_core`).
- **Delivery Conditions**: `deliver` is only valid when all required outputs are present in `available_outputs`.
- **Starting Stock**: `output:activate_joint` is pre-supplied but `treat_core` must still be executed for core formation.

Current observations and environment feedback always override this skill.