# Install Export and Print

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components to achieve the required outputs `export_ready` and `print_ready` with minimal calls.

## Possible Strategies
1. Confirm `export_ready` and `print_ready` are not already installed.
2. Install `export_ready` using `install_export`.
3. Install `print_ready` using `install_print`.
4. Submit the workstation when both outputs are ready.

## Retrieved Lessons
- **dependency-cu09-cu09-r13**: Install `print` directly without prerequisites when `print_ready` is the target.
- **dependency-cu09-cu09-r20**: Avoid installing components with untested prerequisites, but `export` and `print` have no listed dependencies in this task.

## Execution Checklist
1. **Inspect** the current state to confirm `export_ready` and `print_ready` are not already present.
2. **Install Export** using `install_export` if not already ready.
3. **Install Print** using `install_print` if not already ready.
4. **Submit** the work order when both `export_ready` and `print_ready` are confirmed in `available_outputs`.

## Cautions
- Only install components not already in `starting_stock` (e.g., `export_ready` and `print_ready` are not present).
- Ensure sufficient work units (11 available) for installations.
- Submit only when both required outputs are confirmed.
- Avoid installing components with untested prerequisites, but `export` and `print` have no listed dependencies in this task.

Current observations and environment feedback always override this skill.