# Install Export and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components to meet the target output requirements and submit the completed workstation.

## Possible Strategies
Install the Export and Print components in any order, ensuring all prerequisites are met before installation. Since `runtime_ready` is already available from the starting stock, it satisfies the prerequisite for `print_ready`. `export_ready` does not have explicit prerequisites listed in the starting stock, so it can be installed directly.

## Retrieved Lessons
- **Prerequisite Validation**: Ensure `runtime_ready` is available before installing `print_ready` (already satisfied).
- **Direct Installation**: Install `export_ready` and `print_ready` directly since their prerequisites are met.
- **Submission Condition**: Submit only when both `export_ready` and `print_ready` are confirmed in `available_outputs`.

## Execution Checklist
1. **Verify Starting Stock**: Confirm `runtime_ready` is present (already in starting_stock).
2. **Install Export Component**: Use `install_export` to produce `export_ready`.
3. **Install Print Component**: Use `install_print` to produce `print_ready`.
4. **Submit Installation**: Use `submit_installation` when both `export_ready` and `print_ready` are in `available_outputs`.

## Cautions
- **Prerequisite Checks**: Ensure no missing prerequisites for `export_ready` or `print_ready` before installation.
- **Work Unit Management**: Monitor remaining work units (11 available). Each installation consumes 1 unit.
- **Submission Timing**: Submit only when both required outputs are confirmed to avoid irreversible failures.

Current observations and environment feedback always override this skill.