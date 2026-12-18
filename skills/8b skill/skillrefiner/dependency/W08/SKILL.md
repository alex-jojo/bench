---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules

### Starting Stock
- `output:activate_joint` and `output:treat_core` are available by default.
- Other outputs (e.g., `form_core`, `shape_joint`) must be produced via processing.

### Required Processing Sequence
1. **`form_core`** requires `output:treat_core` (from starting stock or prior processing) as prerequisite. Execute `form_core` if not already present.
2. **`shape_joint`** requires `output:activate_joint` (from starting stock) as prerequisite. Execute `shape_joint` if not already present.
3. **`assemble_unit`** requires `output:treat_core`, `output:form_core`, `output:shape_joint`, and `output:activate_joint` (if not in starting stock). Execute `assemble_unit` after all prerequisites are met.
4. **`calibrate_bench`** is required for product delivery but not local orders. Execute `calibrate_bench` if not in starting stock.
5. **`tune_unit`** is required for product delivery. Execute `tune_unit` after `calibrate_bench`.
6. **`package_unit`** is required for product delivery. Execute `package_unit` after `tune_unit`.

### Terminal Acceptance
- **Local order**: Submit via `finish_work_order` after `assemble_unit` (no need for calibration/tuning/packaging).
- **Product delivery**: Submit via `deliver` after completing `form_core`, `assemble_unit`, `calibrate_bench`, `tune_unit`, and `package_unit`.

### Exceptions
- If `output:treat_core` or `output:form_core` are in starting stock, skip their processing.
- `calibrate_bench` has an unlisted prerequisite (observed in W08/R15), but must be executed if not in starting stock.
- `package_unit` is mandatory for delivery (confirmed by W08/R19 failure without it).

### Conflicts
- **`form_core`**: Requires `output:treat_core` (not `calibrate_bench`) as shown in W08/R02 and W08/R11.
- **`assemble_unit`**: Skips prerequisites if they are in starting stock (W08/R10).
- **`tune_unit`**: Requires `calibrate_bench` (W08/R16).

