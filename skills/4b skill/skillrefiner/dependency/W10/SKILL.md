---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules
- **Target: output:treat_core**: Process directly via `treat_core` when no outputs are available. Submit via `finish_work_order` without prior steps.
- **Target: form_core**: Required even if `treated_core` is in starting_stock. Process `form_core` and submit via `finish_work_order`.
- **Target: activate_joint**: Mandatory when no outputs are available in starting_stock. Process `activate_joint` and submit via `finish_work_order`.
- **Target: shape_joint**: Required when `activate_joint` is present in starting_stock or outputs. Process `shape_joint` and submit via `finish_work_order`.
- **Target: tune_unit**: Requires `calibrate_bench` (mandatory even if `assemble_unit` is present). Sequence: `activate_joint` → `shape_joint` → `calibrate_bench` → `tune_unit`. Submit via `finish_work_order`.
- **Product-luma acceptance**: Requires `form_core` and `assemble_unit`. `treat_core` in starting_stock is not required.
- **Product-vela acceptance**: Requires `package_unit` and `tune_unit`. `treat_core` in starting_stock is not required.

## Prerequisites
- `calibrate_bench` is mandatory for `tune_unit` output. Starting_stock does not include `calibrate_bench`.
- `form_core` requires `activate_joint` output (via `activate_joint` operation).
- `assemble_unit` requires `calibrate_bench` output (via `calibrate_bench` operation).

## Terminal Acceptance
- **Delivery orders**: Require all outputs in acceptance rules (e.g., `package_unit` for product-vela).
- **Product-luma**: Must include `form_core` and `assemble_unit` in available_outputs.
- **Product-vela**: Must include `package_unit` and `tune_unit` in available_outputs.

## Unresolved Dependencies
- `calibrate_bench` may require an additional unlisted prerequisite (e.g., `treat_core` or `form_core`) not explicitly defined in tool descriptions.

## Key Observations
- **W10/R11**: `form_core` failed due to missing prerequisite (unobserved input).
- **W10/R14**: `calibrate_bench` failed with missing prerequisite (unlisted input).
- **W10/R16**: `tune_unit` failed despite available outputs, suggesting unobserved dependency.
- **W10/R17**: `package_unit` failed despite required starting_stock items, implying untested prerequisite.

## Conflicts Resolved
- `calibrate_bench` is mandatory for `tune_unit` (W10/R07/R09), despite starting_stock containing `assemble_unit`.
- `form_core` is required for `shape_joint` (W10/R12/R13), even if `treated_core` is present.
