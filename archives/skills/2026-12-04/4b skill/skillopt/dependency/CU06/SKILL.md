

Before installing a component, verify that all prerequisites from the required_output are already available in available_outputs.

Always install runtime first as it is a prerequisite for most components.

If required_output is already in available_outputs, no installation is needed and submit_installation should be called immediately.

Install the component that directly produces the required_output. Do not install other components unless they are prerequisites for the required_output.
