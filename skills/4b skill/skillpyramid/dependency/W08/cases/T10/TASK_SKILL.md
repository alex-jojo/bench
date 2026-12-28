# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Product manufacturing and delivery, ensuring all dependent operations are completed in order to meet delivery acceptance criteria.

## Possible Strategies
Follow the canonical product manufacturing workflow, skipping already completed steps (treated core) and performing required processing in sequence.

## Retrieved Lessons
- **product-manufacturing-process-workflow**: Sequence of steps from core treatment to delivery.
- **dependency-w08-r09**: Starting stock considerations and required outputs for delivery.
- **dependency-w08-r02**: Processing order logic for core formation.

## Execution Checklist
1. **Form Core**: Run `form_core` to produce `output:form_core` using the pre-supplied `output:treat_core`.
2. **Activate Joint**: Execute `activate_joint` to generate `output:activate_joint` (required for `shape_joint`).
3. **Shape Joint**: Run `shape_joint` after `output:activate_joint` is produced.
4. **Assemble Unit**: Complete `assemble_unit` after `form_core` and `shape_joint` are processed.
5. **Calibrate Bench**: Execute `calibrate_bench` following assembly.
6. **Tune Unit**: Run `tune_unit` after calibration and assembly.
7. **Package Unit**: Use `package_unit` to finalize the product.
8. **Deliver**: Submit via `deliver` when all required outputs are present.

## Cautions
- Ensure no redundant steps are performed (e.g., reprocessing `treat_core`).
- Manage work units efficiently (each processing step costs 1 work unit).
- Verify all prerequisites before proceeding (e.g., `activate_joint` is required for `shape_joint`).
- Current observations and environment feedback always override this skill.