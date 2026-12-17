

## Execution Order
- Process tools in prerequisite order: `treat_core` → `form_core` → `activate_joint` → `shape_joint` → `calibrate_bench` → `assemble_unit` → `tune_unit`
- For direct outputs: inspect → process → inspect → submit

## workflow dependencies
- `treat_core` requires `activate_joint` from starting_stock
- `finish_work_order` requires all outputs in `required_output` list
- `shape_joint` requires `activate_joint`
- `assemble_unit` requires `form_core` and `activate_joint`
- `tune_unit` requires `assemble_unit`
- `package_unit` requires `assemble_unit` and `calibrate_bench`

## Submission Rules
- Use `finish_work_order` for product acceptance tasks
- Use `deliver` for delivery tasks
- Submission requires all outputs in the target's acceptance rule to be available

Dependencies: Inspection is required before and after processing steps to confirm available_outputs and episode_completed_operations.
