# Install Print for Ready

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to achieve the required output `print_ready` when no prerequisites are present, ensuring no unnecessary installations that could void the work order.

## Possible Strategies
1. **Inspect Current State**: Verify available outputs and remaining resources to confirm no prerequisites are missing for `print_ready`.
2. **Install Print Component**: Use the `install_print` tool to install the Print component, as it is the only required output.
3. **Submit Installation**: Once `print_ready` is confirmed, submit the work order to complete the task.

## Retrieved Lessons
- **dependency-cu03-cu03-r14**: Avoid installing non-required components without prerequisites to prevent voiding the work order.
- **installation-sequence-with-prereq-validation**: Validate prerequisites before installation, though `print_ready` does not depend on other components.
- **dependency-cu03-cu03-r11**: Follow sequence validation rules, but `print_ready` is standalone and does not require prior installations.

## Execution Checklist
1. **Inspect Available Outputs**: Confirm `glyph_ready` and `runtime_ready` are present (as per starting_stock).
2. **Install Print Component**: Execute `install_print` to produce `print_ready`.
3. **Submit Installation**: Once `print_ready` is confirmed in `available_outputs`, use `submit_installation` to end the work order.

## Cautions
- Do not install components already available (e.g., `glyph_ready`, `runtime_ready` are already present).
- Ensure no missing prerequisites for `print_ready` (none are required in this case).
- If `install_print` fails due to missing prerequisites, the work order is voided immediately.
- Submit only when `print_ready` is confirmed in `available_outputs`.

Current observations and environment feedback always override this skill.