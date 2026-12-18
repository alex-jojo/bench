

## Tool Prerequisites
- **tune_unit**: Requires `assemble_unit`, `form_core`, `treat_core`, and `calibrate_bench` to be available.
- **deliver**: Requires all outputs in the product acceptance rule: `assemble_unit`, `calibrate_bench`, `form_core`, `shape_joint`, `treat_core`, and `tune_unit`.
- **assemble_unit**: Requires `form_core` and `treat_core` (both must be available)
- **package_unit**: Requires `assemble_unit` and `treat_core` (both must be available)
- **product-vela**: Requires `assemble_unit` and `treat_core` (both must be available)

## Dependencies
- **form_core**: Requires `output:treat_core` (starting stock)
- **shape_joint**: Requires `output:activate_joint` (starting stock)
- **assemble_unit**: Requires `output:form_core`, `output:shape_joint`, and `output:treat_core`

## Submission Tool Selection
- If target is `delivered`, use `deliver` tool requiring all product acceptance outputs (`output:package_unit`, `output:tune_unit`).
- For specific outputs (e.g., `output:form_core`), use `finish_work_order` after inspecting starting stock and completing the operation.
- `deliver` requires inspection confirmation of all required outputs.

## Inspection Requirement
- Mandatory inspection (`inspect`) before submission to confirm required output availability.
- Inspection verifies all prerequisites for the target output are met.
- Skipping inspection causes submission failure.
