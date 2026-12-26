

## Always Verify Prerequisites with Inspect
Before performing any processing step that depends on prior outputs, use the inspect tool to confirm all required prerequisites are available in available_outputs. Even if some outputs appear in starting_stock, always verify through inspect that all dependencies are actually available before proceeding.

## Check Completion Requirements Before Submission
Before using finish_work_order or deliver, inspect to ensure all required outputs for the target are present in available_outputs and episode_completed_operations. Only use submission tools when all acceptance rules are satisfied.

## Sequential Processing Validation
After each processing step, use inspect to validate that the operation was successfully recorded in episode_completed_operations and the output is available. Process tools in an order that ensures all prerequisites are completed before attempting operations.

## Error Recovery Strategy
If a processing step fails with "missing_processing_prerequisite", immediately inspect available_outputs and adjust the processing sequence to address missing inputs.
