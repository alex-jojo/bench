# Install Print for Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to achieve the required output `print_ready` when `glyph_ready` and `runtime_ready` are already present.

## Possible Strategies
1. **Inspect Current State**: Verify if `print_ready` is already available using the `inspect` tool.
2. **Install Print Component**: If `print_ready` is not available, install the `install_print` tool to produce `print_ready`.
3. **Submit Installation**: Confirm all required outputs are ready and submit the work order using `submit_installation`.

## Retrieved Lessons
- **dependency-cu07-cu07-r05**: `runtime_ready` is a prerequisite for `glyph_ready`, but `print_ready` does not depend on other components in this scenario.
- **dependency-cu07-cu07-r09**: Install components in a validated sequence to ensure prerequisites are met, though `print_ready` is standalone here.

## Execution Checklist
1. **Inspect Available Outputs**: Use `inspect` to confirm `print_ready` is not already available.
2. **Install Print Component**: If `print_ready` is not ready, execute `install_print` to produce `print_ready`.
3. **Submit Installation**: Once `print_ready` is confirmed, use `submit_installation` to end the work order.

## Cautions
- **Prerequisite Check**: Ensure no missing prerequisites exist before installing `print_ready`. The starting stock includes `glyph_ready` and `runtime_ready`, which are not required for `print_ready`.
- **Single-Use Rule**: Installing an already ready component (e.g., `print_ready`) voids the image. Always verify readiness before installation.
- **Resource Management**: Monitor work units and release candidates. Installing `print_ready` consumes one release candidate and one work unit.
- **Submission Timing**: Submit only when all required outputs (`print_ready`) are confirmed as ready.

Current observations and environment feedback always override this skill.