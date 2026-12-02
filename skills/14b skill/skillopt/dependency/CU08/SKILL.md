

## Critical Dependency Check
Always use the `inspect` tool first to verify available_outputs and identify exact prerequisites for the required_output. Only install components that are explicitly required for the target output.

## Prerequisite Validation
Before installing any component, confirm that all its prerequisites are already present in available_outputs or starting_stock. Installing a component with missing prerequisites voids the image.

## Submission Strategy
Submit immediately when the required_output is ready. After each installation, check if the required_output is now available in available_outputs. Prioritize submission over additional installations to conserve work units and avoid risks.

## Error Prevention
- Never install components already present in available_outputs
- Always verify required_output is achieved before submission
- Maintain sequential installation order to avoid irreversible failures
