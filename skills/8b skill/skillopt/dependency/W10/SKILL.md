

## Required Processing Steps
| Target       | Processing Sequence                              |
|-------------|--------------------------------------------------|
| deliver     | form_core → shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit → deliver |
| form_core   | form_core → finish_work_order                   |
| product-vela| shape_joint → assemble_unit → calibrate_bench → finish_work_order |
| tune_unit   | activate_joint → shape_joint → calibrate_bench → tune_unit → finish_work_order

## Dependency Constraints
- 'form_core' requires no prerequisites (starting stock includes treated_core).
- 'tune_unit' requires activate_joint, shape_joint, and calibrate_bench outputs.
- 'product-vela' requires shape_joint, assemble_unit, and calibrate_bench outputs.
- 'assemble_unit' requires output:form_core to be available before execution.
- 'calibrate_bench' requires output:form_core and output:activate_joint to be available before execution.

## Inspection Requirement
- Mandatory inspection is required before submission for local targets to confirm output availability. Inspection (`inspect`) must occur after every processing step to verify `available_outputs` and track `episode_completed_operations` for submission validation.

## Product Acceptance Rule
- Required outputs: output:assemble_unit, output:package_unit, output:tune_unit
- Missing any invalidates submission
