

## Core Processing Rules
- If `required_output` is `output:treat_core` and `output:treat_core` not in starting_stock: process `treat_core` before submission
- For product-orion targets: process `treat_core` → `form_core` → `assemble_unit` → `activate_joint` → `shape_joint` → `calibrate_bench` → `tune_unit` in sequence
- Use `inspect` to verify `available_outputs` contains all required outputs before calling `finish_work_order`
- Submission requires `available_outputs` to include all required outputs and no irreversible failures

## Processing Order
- `treat_core` requires `activate_joint` from starting stock
- `shape_joint` requires `activate_joint`
- `assemble_unit` requires `form_core` and `shape_joint`
- `package_unit` requires `assemble_unit`
- Steps must be ordered such that each step's inputs are available (from starting stock or prior outputs)
- `treat_core` must be processed before `calibrate_bench`

## Ordered Decisions
1. Check `treat_core` availability before `form_core`
2. Check `activate_joint` availability before `shape_joint`
3. Ensure `assemble_unit` and `tune_unit` are complete before `package_unit`
4. Ensure `calibrate_bench`, `assemble_unit`, and `shape_joint` are complete before `tune_unit`

## Submission Tool Selection
- If the target is 'Produce and deliver one qualified product', use the `deliver` tool.
- If the target is a specific output (e.g., `output:shape_joint`), use the `finish_work_order` tool.
