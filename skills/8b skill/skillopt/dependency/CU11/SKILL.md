

## Prerequisite Check
Before installing any component, use `inspect` to verify all required prerequisites are present in `available_outputs`. If any prerequisite is missing, install it first before proceeding to the target component.

Install only components explicitly required by the work_order's required_output. Do not install unrelated components.

If the required_output is not present, install only the components directly needed to produce it, in the correct order.

## Submission Validation
Only call `submit_installation` when all required outputs are explicitly listed in `available_outputs` and the work order's `required_output` is achieved.
