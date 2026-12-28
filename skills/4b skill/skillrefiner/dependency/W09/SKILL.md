---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules
- **Product-luma target**: Accepts `output:treat_core` from starting_stock without processing. If not present, process `treat_core` → `form_core` → `assemble_unit` → `package_unit`.
- **Product-vela target**: Requires `output:shape_joint` and `output:calibrate_bench`. Starting_stock includes `output:activate_joint` and `output:shape_joint` (pre-qualified). Must process `calibrate_bench` if not present.
- **tune_unit target**: Requires `output:calibrate_bench` as a prerequisite. Must follow sequence: `activate_joint` → `shape_joint` → `calibrate_bench` → `tune_unit`.
- **deliver action**: Requires `package_unit` and all target outputs. Reject if `package_unit` is missing or any required output is uncompleted.
- **assemble_unit**: Requires `activate_joint`, `calibrate_bench`, `shape_joint`, and `treat_core` as inputs.

## Starting Stock
- `output:activate_joint`
- `output:shape_joint`
- `output:treat_core`

## Terminal Acceptance
- **product-luma**: `output:assemble_unit` and `output:package_unit` must be present.
- **product-vela**: `output:shape_joint` and `output:calibrate_bench` must be present.
- **tune_unit**: `output:tune_unit` must be generated.

## Key Observations
- Trace W09/R07 confirms `calibrate_bench` is a prerequisite for `tune_unit`.
- Trace W09/R18 shows `package_unit` is critical for delivery acceptance.
- Trace W09/R12 highlights that `shape_joint` requires `treat_core` and `shape_joint` as prerequisites.
- Trace W09/R06 demonstrates that `calibrate_bench` is mandatory for `assemble_unit` even if starting_stock contains other outputs.

## Conflicts Resolved
- `tune_unit` requires `calibrate_bench` (W09/R07) but not all previous outputs (W09/R12).
- `form_core` requires all inputs (W09/R11), but `shape_joint` only needs `treat_core` and `shape_joint` (W09/R12).
