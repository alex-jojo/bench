

## Prerequisite Validation
Before installing any component, use `inspect` to verify if the required_output's dependencies are already satisfied in `available_outputs`. Always confirm all prerequisite components are installed before attempting to install the target component.

## Target-Focused Installation
Only install components explicitly needed for the `required_output`. Use the `available_outputs` list to avoid unnecessary installations that could create missing prerequisites or consume work units without contributing to the target.

## Conditional Submission
Only call `submit_installation` when the required_output is explicitly listed in `available_outputs`. Avoid premature submission to prevent invalid work orders.

## Dependency Order
Install components in the order they appear in the dependency chain leading to the required_output. Verify prerequisites are available before attempting installation.
