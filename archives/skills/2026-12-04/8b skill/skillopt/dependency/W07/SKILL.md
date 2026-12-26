

## Prerequisite Check Rule
Before performing any processing step, verify that all required inputs for the tool are present in available_outputs. If any prerequisite is missing, do not execute the step. Prioritize producing the missing prerequisite before proceeding.

## Check Available Outputs Before Submission
Always inspect available_outputs and episode_completed_operations before submission to confirm all required outputs are present and processing steps are completed.

## Sequential Processing of Required Steps
Execute processing tools in a sequence that builds toward the final deliverable, ensuring each step's output is used as input for subsequent operations.

## Use Correct Submission
Always use the specified submission tool (deliver or finish_work_order) when all required outputs are completed and the workpiece meets the target.
