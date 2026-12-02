

## Installation Strategy
1. Always check if required_output is already available in available_outputs
2. Only install components explicitly needed for the required_output
3. Stop installation immediately after required_output becomes available

## Follow dependency order
Install components in the sequence that satisfies dependencies for the required output, ensuring prerequisites are met before proceeding.

## Submit only when complete
Submit the installation only after all required outputs are available in the work image to avoid invalid submissions.

## Dependency Check Rule
Before installing any component, verify that all prerequisite outputs listed in the required_output are available in available_outputs. If any prerequisite is missing, delay installation until required components are installed.
