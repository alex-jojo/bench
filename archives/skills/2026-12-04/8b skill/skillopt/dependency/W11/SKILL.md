

## Pre-Submission Validation
Before using any submission tool, inspect available_outputs to confirm all required outputs for the task are present. Verify the submission tool matches the task type (local/product) as specified in the work_order's required_output field.

Before performing a processing step, verify that all required inputs are available in available_outputs.

Do not reprocess an operation that is already present in the starting_stock or has been completed.

### Inspect After Processing
Verify output availability through inspection after each processing step. This confirms successful execution and updates knowledge of completed operations for subsequent steps.
