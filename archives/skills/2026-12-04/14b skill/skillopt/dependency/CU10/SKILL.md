

## Core Installation Principles

1. **Runtime First Rule**: Always install the Runtime component first as it serves as a foundational prerequisite for most components.

2. **Dependency Chain Execution**: Install components in a sequential order that builds toward the required output, ensuring each installation has necessary prerequisites.

3. **Selective Installation**: Only install components explicitly required for the target output to conserve work units and avoid unnecessary steps.

4. **Submission Timing**: Submit the work order only when the required output is confirmed ready in available_outputs, ensuring complete fulfillment of the task requirements.

## Dependency Sequencing
Install the Glyph component before Font in all cases, suggesting a dependency hierarchy between these components.

## Prerequisite Verification
Always use the inspect tool first to determine which components are required for the target output. Do not assume dependencies - check available_outputs and starting_stock to identify necessary installations.

## Target-Focused Installation
Only install components that are explicitly required for the required_output. Avoid installing components not listed in dependencies inferred from inspect results. Always verify required_output is not already present in available_outputs before installing new components.
