

## Prerequisite Validation
Before installing any component, use the `inspect` tool to verify that all prerequisites for that component are already present in the available_outputs list. Do not proceed with installation if dependencies are unmet.

## Target-Focused Installation Rule
Only install components that are explicitly required to achieve the required_output. If the target output is already ready, submit immediately without installing additional components.

## Resource Conservation Rule
Each installation attempt consumes work units. Only perform installations that are strictly necessary to achieve the required_output and avoid wasting resources on redundant operations.

## Submission Protocol
Submit the work order only after using `inspect` to confirm that the `required_output` is present in available_outputs and all prerequisites for it have been satisfied.
