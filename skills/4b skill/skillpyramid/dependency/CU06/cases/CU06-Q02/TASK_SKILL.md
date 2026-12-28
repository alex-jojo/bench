# Install Export for Target Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export component to achieve the target output `export_ready`, ensuring all constraints and dependencies are respected.

## Possible Strategies
1. **Check Readiness**: Verify if `export_ready` is already in `available_outputs`.
2. **Install if Required**: If `export_ready` is not present, install the Export component using `install_export`.
3. **Submit**: Once `export_ready` is confirmed, submit the work order via `submit_installation`.

## Retrieved Lessons
- **Systematic Installation**: Follow dependency rules and single-use constraints (from `ordered-component-installation-for-output`).
- **Prerequisite Validation**: Ensure no missing dependencies before installation (from `dependency-cu06-cu06-r15`).

## Execution Checklist
1. **Inspect Current State**: Use `inspect` to confirm `available_outputs` and remaining resources.
2. **Check for `export_ready`**: If `export_ready` is not present:
   - Execute `install_export` to produce `export_ready`.
   - Verify the installation succeeds and `export_ready` is added to `available_outputs`.
3. **Submit Installation**: Run `submit_installation` only when `export_ready` is explicitly ready.

## Cautions
- **Single-Use Rule**: Do not reinstall `export_ready` if it is already ready; this voids the image.
- **Dependency Check**: While `install_export` has no explicit prerequisites, ensure no implicit dependencies exist (e.g., system-wide requirements).
- **Work Unit Management**: Use work units only for necessary installations; submission consumes no units.
- **Submission Validation**: Submit only when `export_ready` is confirmed in `available_outputs`.

Current observations and environment feedback always override this skill.