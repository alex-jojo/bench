

## Dependencies
- `form_core` requires `treat_core` and `calibrate_bench`
- `shape_joint` requires `activate_joint` and `calibrate_bench`
- `assemble_unit` requires `form_core` and `shape_joint`
- `calibrate_bench` requires `assemble_unit`
- `tune_unit` requires `assemble_unit` and `calibrate_bench`
- `package_unit` requires `assemble_unit`, `calibrate_bench`, and `tune_unit`
- `finish_work_order` requires target output (e.g., `form_core`, `calibrate_bench`, or `product-nova`)
- When required_output is `output:assemble_unit`, process [treat_core, form_core, activate_joint, shape_joint] in sequence before assemble_unit

## Ordered Decisions
- If `assemble_unit` is not available, then `tune_unit` cannot be used. If `assemble_unit` and `calibrate_bench` are not available, then `package_unit` cannot be used. If `treat_core` is already in starting_stock, then `treat_core` cannot be reapplied. If `assemble_unit` is not available, then `calibrate_bench` cannot be used.

## State Transitions
- `form_core` adds `output:form_core` to available_outputs
- `shape_joint` adds `output:shape_joint`
- `assemble_unit` adds `output:assemble_unit`
- `calibrate_bench` adds `output:calibrate_bench`
- `tune_unit` adds `output:tune_unit`
- `package_unit` adds `output:package_unit`
- `inspect` reports available_outputs and completed operations

## Workflow Specifications
- Product delivery requires: `assemble_unit` → `calibrate_bench` → `tune_unit` → `package_unit` in sequence
- Local targets require: Identify processing step that generates `required_output` (e.g., `shape_joint` for `output:shape_joint`), perform that step, then inspect before using `finish_work_order`
