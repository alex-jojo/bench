

## Prerequisite Check Rule

**If** the component to be installed has any prerequisites not in available_outputs, **then** the installation is invalid.

**Conditions**: 
- `available_outputs` contains all prerequisites for the target component
- `required_output` matches the component being installed

**Effect**: 
- Installation of the component is only allowed if all prerequisites are present in available_outputs.

## Rule: Installation Order Constraints
Components must be installed in an order that satisfies all dependencies, as determined by the task's starting_stock and available_outputs.

**Conditions**: 
- Prerequisites for the target component are present in available_outputs
- The component is not already ready

**Effect**: 
- Installation proceeds only when all dependencies are met.

## Rule: Required Output First
Install the `required_output` component before submission. If already ready, skip installation.

**Conditions**: 
- `required_output` is not already ready
- All prerequisites for `required_output` are met

**Effect**: 
- `install_required_output` is mandatory before submission.

## Rule: Submit Only When Ready
Submit the work order only when the `required_output` is in `available_outputs`.

**Conditions**: 
- `required_output` is ready
- All other required components are installed

**Effect**: 
- `submit_installation` is allowed only when `required_output` is ready.
