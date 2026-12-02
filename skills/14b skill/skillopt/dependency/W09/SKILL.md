

## Prerequisite Validation
Always use the `inspect` tool first to verify available_outputs and completed operations. Only proceed with processing steps that have all required prerequisites met.

## Submission Requirements
Use `finish_work_order` only when all outputs in the target's acceptance rule are present in available_outputs, as confirmed by a prior `inspect` operation.

## Processing Order Rules
Follow the dependency chain implied by the acceptance rules: core-forming/treatment → joint-activation/shaping → assembly → packaging. Never repeat completed operations or process without required inputs.

## Resource Awareness
Monitor work_units and remaining_calls through inspect to avoid attempting operations when resources are insufficient.
