

## Prerequisite Validation
Before installing any component, use `inspect` to verify all prerequisites for the target output are satisfied in available_outputs. Never install a component if dependencies are unmet, even if it appears in the tool list.

## Critical Installation Rule
Always verify if the required_output is already present in available_outputs before performing any installation actions. If the target output is already ready, immediately submit using `submit_installation` without additional steps.

## Resource Awareness
Monitor work_units and remaining_calls to ensure sufficient resources for prerequisite installations before attempting to install the target component.

## Dependency Chain Analysis
If required_output is not present, use `inspect` to determine the full dependency chain. Install only the missing prerequisites in the correct order before attempting to install the target component.
