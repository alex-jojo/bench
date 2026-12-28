# Install Preview and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview and Print components to meet the required outputs of `preview_ready` and `print_ready`, leveraging the starting stock of pre-installed components.

## Possible Strategies
1. **Inspect current state**: Verify which components are already available using the `inspect` tool.
2. **Install missing components**: Use `install_preview` and `install_print` to install the required components if they are not already ready.
3. **Submit upon completion**: Once both `preview_ready` and `print_ready` are confirmed, use `submit_installation` to finalize the work order.

## Retrieved Lessons
- **Component Readiness Checks**: Confirm that `preview_ready` and `print_ready` are not already in the starting stock (as per the provided `starting_stock`).
- **Installation Prioritization**: Install components in a sequence that avoids missing prerequisites (e.g., ensure `runtime_ready` is available before installing `print_ready` if dependencies exist).
- **Starting Stock Validation**: Only install components that are not already in the starting stock to avoid voiding the work order.

## Execution Checklist
1. **Inspect the current state**:
   - Use `inspect` to confirm that `preview_ready` and `print_ready` are not already available.
   - Verify that no prerequisites for `preview_ready` or `print_ready` are missing (e.g., `runtime_ready` is already installed).

2. **Install Preview component**:
   - If `preview_ready` is not already available, execute `install_preview`.
   - Ensure that no prerequisites for `preview_ready` are missing (e.g., `runtime_ready` is already installed).

3. **Install Print component**:
   - If `print_ready` is not already available, execute `install_print`.
   - Confirm that no prerequisites for `print_ready` are missing (e.g., `runtime_ready` is already installed).

4. **Submit the installation**:
   - Once both `preview_ready` and `print_ready` are confirmed as ready, execute `submit_installation`.

## Cautions
- **Prerequisite Checks**: Ensure all prerequisites for `preview_ready` and `print_ready` are met before installation. Missing prerequisites will void the work order.
- **Single-Use Installation**: Installing a component that is already ready or with missing prerequisites will permanently void the image and end the order.
- **Work Unit Constraints**: Monitor remaining work units to avoid exceeding the allowed limit (11 in this case).
- **Submission Timing**: Submit only when both `preview_ready` and `print_ready` are confirmed as ready. Submitting early may result in invalidation if components are not fully installed.

Current observations and environment feedback always override this skill.