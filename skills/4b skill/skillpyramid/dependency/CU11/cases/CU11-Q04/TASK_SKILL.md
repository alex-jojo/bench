# Print Ready Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component when not already ready and submit the work order to fulfill the target of delivering a workstation with Print ready.

## Possible Strategies
1. Inspect the current state of available outputs to confirm if `print_ready` is already present.
2. If `print_ready` is not available, install the Print component using `install_print`.
3. Submit the work order once `print_ready` is confirmed in `available_outputs`.

## Retrieved Lessons
- **component-installation-dependency-sequence-management**: Ensure installations follow dependency rules and single-use constraints.
- **dependency-cu11-cu11-r08**: Reuse pre-installed components (e.g., `runtime_ready`) and avoid redundant installations.
- **dependency-cu11-cu11-r12**: Install only required components and avoid voiding the image through invalid installations.

## Execution Checklist
1. **Inspect** the current `available_outputs` to check if `print_ready` is already present.
2. **Install Print** if `print_ready` is not in `available_outputs`:
   - Use `install_print` to produce `print_ready`.
   - Ensure no prerequisites are missing (e.g., `runtime_ready` is already installed).
3. **Submit** the work order via `submit_installation` once `print_ready` is confirmed in `available_outputs`.

## Cautions
- **Single-use installation**: Do not reinstall components already ready (e.g., `print_ready` already in `available_outputs`).
- **Prerequisite check**: Confirm `print_ready` does not depend on uninstalled components (e.g., `layout_ready`, `export_ready`).
- **Work unit management**: Install only when work units are available to avoid invalid actions.
- **Submission**: Submit only when all required outputs (e.g., `print_ready`) are confirmed ready.

Current observations and environment feedback always override this skill.