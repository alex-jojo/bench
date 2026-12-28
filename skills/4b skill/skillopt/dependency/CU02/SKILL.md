

### Required Output Installation Precedence
If the task requires `required_output`, then `required_output` must be installed before any other component can be installed. Installing any other component without first installing `required_output` results in a prerequisite failure.

### Component Installation Validity
An installation attempt is invalid if:
- The component being installed is not `required_output`
- `required_output` has not been installed yet
This ensures all tasks complete with the required output available.

### Supplier-Locked Component Check
If the required_output is not already ready and the component to be installed is not in the list of supplier-locked components, the installation fails due to missing prerequisites.

### Work Unit Installation Logic
If the component is not ready and work_units >= 1, then install it. This consumes one work unit and marks the component as ready.
