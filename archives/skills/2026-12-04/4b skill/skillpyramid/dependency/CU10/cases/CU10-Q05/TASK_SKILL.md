# Install Preview and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview and Print components on the workstation when they are not already ready, ensuring both outputs are confirmed as ready before submission.

## Possible Strategies
1. **Inspect current state**: Verify if `preview_ready` and `print_ready` are already available in `available_outputs`.
2. **Install missing components**: If either component is missing, install it using the corresponding `install_` tool.
3. **Submit when complete**: Finalize the order only after both required outputs are explicitly present in `available_outputs`.

## Retrieved Lessons
- **Sequential installation**: Follow dependency chains to ensure prerequisites are met before installing components (e.g., `runtime_ready` may be a hidden prerequisite for `print_ready`).
- **Prerequisite checks**: Avoid installing components with missing prerequisites to prevent voiding the image.

## Execution Checklist
1. **Inspect current state**: Use `inspect` to confirm the status of `preview_ready` and `print_ready`.
2. **Install Preview if missing**: If `preview_ready` is not present, execute `install_preview`.
3. **Install Print if missing**: If `print_ready` is not present, execute `install_print`.
4. **Submit when ready**: Use `submit_installation` only after both `preview_ready` and `print_ready` are confirmed in `available_outputs`.

## Cautions
- **Avoid reinstalling ready components**: Installing a component that is already ready voids the image.
- **Check prerequisites**: Ensure no missing dependencies (e.g., `runtime_ready`) are present before installing `print_ready`.
- **Manage work units**: Install only when work units are available to avoid irreversible failures.
- **Submit only when complete**: Do not submit until both required outputs are explicitly ready.

Current observations and environment feedback always override this skill.