# Install Preview and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview and Print components on a workstation to meet the required outputs, ensuring minimal calls and resource usage.

## Possible Strategies
1. **Inspect Current State**: Verify that Preview and Print are not already ready.
2. **Install Required Components**: Install Preview and Print in any order, as they have no dependencies.
3. **Submit**: Finalize the task once both components are ready.

## Retrieved Lessons
- **component-installation-dependency-sequence-management**: Ensure components are installed in a valid sequence, respecting prerequisites.
- **dependency-cu11-cu11-r08**: Track resources and avoid redundant installations.
- **dependency-cu11-cu11-r11**: Validate required outputs and ensure installations align with task goals.

## Execution Checklist
1. **Inspect**: Use `inspect` to confirm that `preview_ready` and `print_ready` are not already available.
2. **Install Preview**: Execute `install_preview` if `preview_ready` is not already available.
3. **Install Print**: Execute `install_print` if `print_ready` is not already available.
4. **Submit**: Use `submit_installation` when both `preview_ready` and `print_ready` are confirmed as ready.

## Cautions
- **Avoid Redundant Installations**: Do not install components that are already ready (e.g., `runtime_ready` is pre-installed but not required for Preview/Print).
- **Resource Management**: Ensure work units are sufficient for installations. The task has 11 work units, which should be enough for two installations.
- **Dependency Checks**: If Preview or Print require additional prerequisites (e.g., `layout_ready`), install them first. However, based on starting_stock, only `runtime_ready` is pre-installed, which may be sufficient.
- **Submit Only When Ready**: Submit only after both `preview_ready` and `print_ready` are confirmed in `available_outputs`.

Current observations and environment feedback always override this skill.