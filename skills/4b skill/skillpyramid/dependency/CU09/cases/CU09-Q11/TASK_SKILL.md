# Install Preview and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview and Print components to achieve the required outputs `preview_ready` and `print_ready` when they are not already available.

## Possible Strategies
1. Inspect the current available outputs to confirm `preview_ready` and `print_ready` are not already present.
2. Install the `install_preview` tool to achieve `preview_ready`.
3. Install the `install_print` tool to achieve `print_ready`.
4. Submit the work order when both outputs are confirmed as ready.

## Retrieved Lessons
- **dependency-cu09-cu09-r13**: Use standardized installation for `print_ready` by directly installing `install_print`.
- **dependency-cu09-cu09-r19**: Follow sequential installation logic to ensure components are installed in the correct order.
- **dependency-cu09-cu09-r06**: Validate prerequisites before installing `install_print` to avoid voiding the image.

## Execution Checklist
1. **Inspect** the current available outputs to confirm `preview_ready` and `print_ready` are not already present.
2. **Install Preview**: If `preview_ready` is not present, execute `install_preview` to produce `preview_ready`.
3. **Install Print**: If `print_ready` is not present, execute `install_print` to produce `print_ready`.
4. **Submit**: Once both `preview_ready` and `print_ready` are confirmed in `available_outputs`, submit the work order using `submit_installation`.

## Cautions
- **Avoid voiding the image**: Do not install a component that is already ready (`preview_ready` or `print_ready`). Use `inspect` to verify availability first.
- **Prerequisite validation**: Ensure all prerequisites for `install_print` are met (e.g., `runtime_ready`, `text_ready`, etc.) before installation, as missing prerequisites can void the image.
- **Work unit constraints**: Install only when work units are available. Installing without sufficient work units has no effect.
- **Submit only when ready**: Submit the work order **only** after both `preview_ready` and `print_ready` are confirmed in `available_outputs`.

Current observations and environment feedback always override this skill.