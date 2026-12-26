

## Input Verification Rule
Before executing any processing step, check starting_stock and available_outputs to confirm all required inputs are present. Use the inspect tool to validate availability of prerequisites before proceeding.

## Submission Verification Rule
Before using finish_work_order or deliver, explicitly check available_outputs to ensure all required outputs specified in the task are present. Use inspect to confirm completion of all necessary processing steps.

### Inspect Before Processing
Always inspect initial state to identify available outputs and determine required processing steps. This prevents unnecessary operations and ensures prerequisites are met.

### Inspect After Processing
Verify output availability through inspection after each processing step. This confirms successful completion and ensures outputs meet acceptance criteria before proceeding.
