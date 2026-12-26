

## Prerequisite Verification
Before installing any component, use the `inspect` tool to confirm all required prerequisites are present in available_outputs. Installation should only proceed if all dependencies are satisfied.

## Target-Focused Installation
Only install components explicitly required for the target required_output. Avoid installing components that are not listed as prerequisites in the system prompt.

## Installation Sequencing
Always install Runtime first as it is a foundational prerequisite for most components.

Install Glyph and Font components before target-specific components, as they form common prerequisites.

Only install components that are necessary to achieve the required_output, avoiding unnecessary installations.

## Resource Management
Prioritize installation order to minimize work unit consumption while ensuring all prerequisites are satisfied before final component installation.

Avoid installing components that are not required for the target output to prevent unnecessary resource expenditure.
