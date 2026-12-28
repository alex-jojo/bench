# Install Print for Requirement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to achieve the required `print_ready` state when no dependencies are present, leveraging existing resources like `glyph_ready` and `runtime_ready`.

## Possible Strategies
1. Directly install the `print` component since no prerequisites are listed in the starting stock.
2. Use the `install_print` tool to produce `print_ready` without requiring prior installations.
3. Submit the work order once `print_ready` is confirmed.

## Retrieved Lessons
- **install-single-component**: Installs a single component (e.g., `print`) without prerequisites, ensuring no unnecessary dependencies.
- **dependency-based-installation-sequence**: Ensures no dependency chains are violated, as `print_ready` has no listed prerequisites.

## Execution Checklist
1. **Inspect Current State**: Confirm `print_ready` is not already available (no prior installations of `print`).
2. **Install Print**: Use `install_print` to produce `print_ready`.
3. **Verify Readiness**: Check `available_outputs` to confirm `print_ready` is marked as ready.
4. **Submit**: Use `submit_installation` to end the work order when `print_ready` is achieved.

## Cautions
- Ensure no prerequisites are missing before installing `print`. If dependencies are present, the installation will fail and void the image.
- Do not install components already ready (e.g., `glyph_ready`, `runtime_ready`) unless required by the task.
- Submit only when all requested outputs (e.g., `print_ready`) are confirmed as ready.

Current observations and environment feedback always override this skill.