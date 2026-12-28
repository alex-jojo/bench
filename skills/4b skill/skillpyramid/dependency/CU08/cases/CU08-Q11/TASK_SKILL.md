# Install Preview and Print for Use

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview and Print components to meet the required output of `preview_ready` and `print_ready`, leveraging existing ready components and available work units.

## Possible Strategies
1. **Inspect Current State**: Verify that `preview_ready` and `print_ready` are not already in `available_outputs`.
2. **Install Missing Components**: Use `install_preview` and `install_print` tools to install the required components.
3. **Submit Workstation**: Once both components are ready, submit the workstation to complete the task.

## Retrieved Lessons
- **dependency-cu08-cu08-r07**: Install components in sequence if dependencies exist, but in this case, Preview and Print can be installed directly as they are not in starting_stock.
- **install-single-component**: Install a single component when no prerequisites are needed, which applies here since Preview and Print are not already ready.

## Execution Checklist
1. **Inspect** the current state to confirm `preview_ready` and `print_ready` are not already available.
2. **Install Preview** using `install_preview` to produce `preview_ready`.
3. **Install Print** using `install_print` to produce `print_ready`.
4. **Submit** the workstation using `submit_installation` when both outputs are confirmed as ready.

## Cautions
- **Do not install already ready components** (e.g., `runtime_ready`, `layout_ready`) as it voids the image.
- **Ensure work units are available** before attempting installations. Each installation consumes one work unit.
- **Check prerequisites** for each component. While `layout_ready` is already present, ensure no other hidden dependencies exist for `preview_ready` or `print_ready`.
- **Submit only when both outputs are ready** to avoid invalid submissions.

Current observations and environment feedback always override this skill.