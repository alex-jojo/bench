---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules
- **Target-specific processing**: If the target is `output:treat_core`, execute `treat_core`. If the target is `output:formed_core`, execute `form_core`. For `output:activate_joint`, execute `activate_joint`. For `output:shape_joint`, execute `shape_joint`. For `output:calibrate_bench`, execute `calibrate_bench`. For `output:package_unit`, execute `package_unit`. For `output:deliver`, execute `deliver` only if `package_unit` is completed.
- **Product-nova acceptance**: Requires `activate_joint`, `shape_joint`, `assemble_unit`, and `tune_unit`. Starting stock items like `form_core`, `calibrate_bench`, and `treat_core` are optional.
- **Assemble_unit**: Requires all outputs in its acceptance rule (e.g., `calibrate_bench`, `form_core`), not just individual processed outputs.
- **Deliver**: Requires `package_unit` in its acceptance rule. If missing, `deliver` fails.
- **Terminal acceptance**: Submit via `finish_work_order` only if all target outputs are in `available_outputs`.

## Key Observations
- **W02/R01**: `treat_core` is sufficient for target `output:treat_core`.
- **W02/R02**: `form_core` is sufficient for target `output:formed_core`.
- **W02/R03**: `activate_joint` directly produces `output:activate_joint`.
- **W02/R04**: `shape_joint` directly produces `output:shape_joint`.
- **W02/R06**: `calibrate_bench` is required for target `output:calibrate_bench`.
- **W02/R07**: `activate_joint`, `shape_joint`, `assemble_unit`, `tune_unit` suffice for product-nova.
- **W02/R09**: All six operations (activate_joint, calibrate_bench, form_core, shape_joint, assemble_unit, tune_unit) are required for product-nova.
- **W02/R20**: `deliver` fails without `package_unit`.
- **W02/R11**: `form_core` fails due to unobserved dependencies.
- **W02/R13**: `assemble_unit` fails without `shape_joint`.
- **W02/R15**: `assemble_unit` fails due to unmet dependencies.

