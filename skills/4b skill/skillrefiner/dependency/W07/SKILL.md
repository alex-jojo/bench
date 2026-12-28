---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules
- **Target validation**: The work order's target output must be present in available_outputs. For `form_core`, it must be executed regardless of `treat_core` availability. For `shape_joint`, `activate_joint` is a prerequisite. For `product-nova`, outputs `activate_joint`, `shape_joint`, `assemble_unit`, and `tune_unit` are required.
- **Prerequisites**: `assemble_unit` requires `form_core`, `treat_core`, and `activate_joint` (output of `activate_joint`). `shape_joint` requires `activate_joint`. `tune_unit` is mandatory after `assemble_unit` for `product-nova`.
- **Calibrate_bench**: Required for targets involving calibration, but its position in the workflow is flexible. It must be executed if the target depends on `calibrate_bench`.
- **Package_unit**: Required for delivery and `product-nova` acceptance. Missing `package_unit` results in terminal rejection.
- **Terminal acceptance**: `deliver` and `finish_work_order` require all outputs in the target's acceptance rules. Missing any required output (e.g., `package_unit` for delivery) leads to rejection.

## Key Observations
- **W07/R06**: `calibrate_bench` is required for the target, but other steps (e.g., `shape_joint`, `assemble_unit`) are optional.
- **W07/R07**: `product-nova` requires all four outputs (`activate_joint`, `shape_joint`, `assemble_unit`, `tune_unit`).
- **W07/R17**: `package_unit` failure due to missing prerequisites, indicating unobserved dependencies.
- **W07/R01**: `treat_core` can be a valid target if directly available in starting_stock.
- **W07/R03**: `activate_joint` alone meets the target without additional steps.

## Conflicts Resolved
- `calibrate_bench` is required for some targets but not others. Its position in the workflow is flexible.
- `assemble_unit` requires `activate_joint` (output of `activate_joint`) even if `form_core` and `treat_core` are present in starting_stock.
- `package_unit` is mandatory for delivery and `product-nova` acceptance, with missing steps leading to terminal rejection.
