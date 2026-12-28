# Install Print for Target Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to achieve the required output of `print_ready` when no prerequisites are present in the starting stock.

## Possible Strategies
- Directly install the `print_ready` component since it is not in the starting stock and no prerequisites are required for `print_ready`.
- Verify that no other components are needed beyond the required output to avoid voiding the work order.

## Retrieved Lessons
- **dependency-cu03-cu03-r14**: Avoid installing non-required components without prerequisites, as it voids the work order.
- **dependency-cu03-cu03-r09**: Validate component dependencies to ensure installations are valid and do not trigger irreversible failures.

## Execution Checklist
1. **Inspect** the current available outputs to confirm `print_ready` is not already present.
2. **Install** the `print_ready` component using the `install_print` tool.
3. **Submit** the work order once `print_ready` is confirmed in `available_outputs`.

## Cautions
- Do not install additional components unless they are explicitly required. Installing unused components voids the work order.
- Ensure no prerequisites are missing for `print_ready` before installation. Missing prerequisites void the image and end the order.
- Submit immediately when `print_ready` is confirmed to avoid unnecessary calls.

Current observations and environment feedback always override this skill.