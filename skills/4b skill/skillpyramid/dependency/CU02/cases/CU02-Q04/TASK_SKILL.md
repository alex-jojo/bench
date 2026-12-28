# Install Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to achieve the target output of `print_ready` when it is not already available.

## Possible Strategies
Install the `print_ready` component directly since it is not already in the starting stock and no dependency chains are indicated in the available tools.

## Retrieved Lessons
- **component-installation-pattern-with-dependency-chains**: Direct installation logic for components with no explicit dependencies.
- **dependency-cu02-cu02-r13**: Confirm that `install_print` directly produces `print_ready`, which is the required output.

## Execution Checklist
1. **Inspect current state**: Verify that `print_ready` is not already available in `available_outputs`.
2. **Install Print component**: Use `install_print` to produce `print_ready`.
3. **Submit installation**: Confirm `print_ready` is ready and submit using `submit_installation`.

## Cautions
- Ensure no prerequisites are missing before installation; installing a ready component voids the image.
- Work units must be available for installation.
- Submit only when `print_ready` is confirmed as ready.