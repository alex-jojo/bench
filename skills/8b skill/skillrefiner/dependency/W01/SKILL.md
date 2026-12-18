---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules
- **Starting stock**: `treat_core`, `calibrate_bench`, `activate_joint` are pre-available. If `treat_core` is missing, execute `treat_core` first.
- **Direct outputs**: `treat_core` (no prerequisites), `calibrate_bench` (no prerequisites), `activate_joint` (no prerequisites) produce their outputs directly.
- **Prerequisites**: `form_core` requires `treat_core`; `shape_joint` requires `activate_joint`; `assemble_unit` requires `form_core` and `treat_core`; `tune_unit` requires `assemble_unit` and `calibrate_bench`.
- **Ordering**: `activate_joint` must precede `shape_joint`; `calibrate_bench` must precede `assemble_unit`.
- **Product-nova**: Requires `assemble_unit` and `tune_unit` (mandatory). `form_core` is optional if `treat_core` is in starting stock.
- **Product-luma**: Requires `assemble_unit`, `package_unit`, or `tune_unit` in addition to `treat_core`, `shape_joint`, `calibrate_bench`, and `form_core`.
- **Delivery**: Requires `package_unit` output. Submit via `deliver` only if `package_unit` is available.
- **Terminal acceptance**: `finish_work_order` accepts `product-nova` if `assemble_unit` and `tune_unit` are present. `deliver` accepts `product-luma` if `package_unit` is present.

## Exceptions
- If `treat_core` is in starting stock, `form_core` can proceed without reprocessing `treat_core`.
- `calibrate_bench` is optional if `calibrated_fixture` is in starting stock.
- `package_unit` is mandatory for delivery but optional for product-luma acceptance.

## Unresolved
- The exact dependency chain for `tune_unit` remains untested in some scenarios.
- Whether `calibrate_bench` is strictly required for `assemble_unit` in all cases is unresolved.

