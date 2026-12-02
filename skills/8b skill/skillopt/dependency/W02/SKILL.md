

## Sequential Processing
Execute tools in a logical sequence that builds required outputs, following the order implied by the task's acceptance rules.

## Check Available Outputs
Before performing any processing step, use the inspect tool to verify all required inputs are available in available_outputs. If any prerequisites are missing, prioritize completing them before proceeding.

## Utilize Starting Stock
Always check starting_stock for pre-existing outputs. Use these as inputs for subsequent processing steps whenever possible to avoid redundant operations.

## Inspect Before Processing
Always check available_outputs and episode_completed_operations before initiating new processing steps to confirm prerequisites are met.
