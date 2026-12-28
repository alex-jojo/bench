# Print Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to achieve the required output `print_ready` when all other dependencies are already satisfied.

## Possible Strategies
1. **Verify Availability**: Confirm that `print_ready` is not already in `available_outputs`.
2. **Install Print**: Use the `install_print` tool to install the Print component.
3. **Submit Workstation**: Once `print_ready` is confirmed, submit the workstation using `submit_installation`.

## Retrieved Lessons
- **dependency-cu12-cu12-r14**: Ensure no missing prerequisites exist before installation. The system explicitly marked previous attempts to install `print_ready` as invalid due to unmet dependencies, but this task's starting_stock includes `runtime_ready`, which may satisfy required prerequisites.
- **dependency-cu12-cu12-r01**: Verify that starting_stock components (e.g., `runtime_ready`) are already installed and available.

## Execution Checklist
1. **Inspect Current State**: Use `inspect` to confirm `print_ready` is not in `available_outputs`.
2. **Install Print Component**: Execute `install_print` to install the Print component.
3. **Submit Workstation**: Once `print_ready` is confirmed in `available_outputs`, use `submit_installation` to complete the task.

## Cautions
- **Prerequisite Check**: Ensure all prerequisites for `print_ready` are met (e.g., `runtime_ready` is already installed). Missing prerequisites will void the image.
- **Single-Use Installation**: Installing a component that is already ready or with missing prerequisites permanently voids the image. Avoid redundant installations.
- **Submit Only When Ready**: Submit the workstation only after all requested outputs (`print_ready`) are confirmed in `available_outputs`.

Current observations and environment feedback always override this skill.