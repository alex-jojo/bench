# Install Print and Submit

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to achieve the required `print_ready` state and submit the workstation for validation.

## Possible Strategies
- Directly install the `print_ready` component since it is not already present in the starting stock.
- Submit immediately after installation, as no additional components are required for the task.

## Retrieved Lessons
- **install-single-component**: Installs a single component (e.g., `print`) without requiring prior installations, ensuring minimal steps.
- **dependency-based-installation-sequence**: Ensures no unnecessary dependencies are installed, avoiding image voiding.

## Execution Checklist
1. **Check availability**: Confirm `print_ready` is not already in `available_outputs` (starting stock does not include it).
2. **Install Print**: Use `install_print` to install the component, producing `print_ready`.
3. **Submit**: Use `submit_installation` to finalize the work order once `print_ready` is confirmed.

## Cautions
- Avoid installing `print` if it is already ready, as this voids the image.
- Ensure no other components are installed unless explicitly required by the task.
- Submit only when `print_ready` is confirmed in `available_outputs`.

Current observations and environment feedback always override this skill.