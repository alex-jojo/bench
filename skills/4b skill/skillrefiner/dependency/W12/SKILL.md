---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules
- **Starting Stock**: `treated_core`, `activated_joint`
- **Target: activate_joint**: Use `activate_joint` directly. No prerequisites required.
- **Target: shape_joint**: Requires `activate_joint` as input. Execute `shape_joint` after `activate_joint`.
- **Target: calibrate_bench**: Use `calibrate_bench` directly. No prerequisites required.
- **Target: product-orion**: Requires `assemble_unit` and sequence `tune_unit → treat_core → form_core → assemble_unit`. `calibrate_bench` is not required.
- **Target: deliver**: Requires all outputs in acceptance rule (e.g., `assemble_unit`, `tune_unit`, `form_core`, `calibrate_bench`, `package_unit`).
- **Target: package_unit**: Requires `assemble_unit` as input.
- **Target: finish_work_order**: Requires all outputs in acceptance rule (e.g., `assemble_unit`, `tune_unit`, `form_core`, `calibrate_bench`, `package_unit`).

## Prerequisites
- `form_core` requires `treated_core`
- `assemble_unit` requires `form_core`, `tune_unit`, `shape_joint`
- `package_unit` requires `assemble_unit`
- `calibrate_bench` requires `treated_core` and `form_core` (observed in W12/R14, but not required for product-orion)

## Acceptance Rules
- **product-orion**: `assemble_unit` and sequence `tune_unit → treat_core → form_core → assemble_unit`
- **deliver**: All outputs in acceptance rule (e.g., `form_core`, `assemble_unit`, `activate_joint`, `shape_joint`, `calibrate_bench`, `tune_unit`, `package_unit`)

## Terminal Acceptance
- `deliver` or `finish_work_order` only if all acceptance rules are met.

## Conflicts Resolved
- **W12/R07**: `calibrate_bench` not required for product-orion despite being in acceptance rules for other targets.
- **W12/R16**: `package_unit` requires `assemble_unit` (confirmed by W12/R17).
- **W12/R05**: Product acceptance requires all listed outputs, including `calibrate_bench` (but not for product-orion).
