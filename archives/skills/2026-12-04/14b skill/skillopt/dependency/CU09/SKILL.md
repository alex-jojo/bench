

## Prerequisite Verification
Always use the `inspect` tool first to confirm available outputs and identify prerequisites for the required component before attempting installation. Do not assume dependencies based on component names.

## Dependency Chain Awareness
Understand that some components have implicit dependencies. For example, installing `screen_ready` may require `layout_ready` to be present first. Use inspection to validate prerequisite chains.

## Submission Discipline
Only execute submit_installation when the required_output is explicitly present in available_outputs and all dependent components are successfully installed.

## Target-Focused Installation
Only install components that are explicitly required for the target output. Avoid installing components that do not contribute to the required_output. Verify dependencies through inspection rather than assumptions.
