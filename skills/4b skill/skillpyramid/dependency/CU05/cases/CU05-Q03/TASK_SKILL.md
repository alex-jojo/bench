# Install Print for Target Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to achieve the required `print_ready` output when no prerequisites are indicated in the starting stock.

## Possible Strategies
Install the `install_print` tool directly since no prerequisites are indicated in the starting stock. Verify that `print_ready` is not already available, then submit the work order once installed.

## Retrieved Lessons
- **sequential-component-installation-with-dependency-chains**: Install components in order to avoid voiding the image, but no dependencies are required for `print_ready` in this case.
- **dependency-cu05-cu05-r19**: Manage resources efficiently by installing only necessary components and avoiding redundant steps.

## Execution Checklist
1. **Inspect Current State**: Confirm `print_ready` is not in `available_outputs` (starting stock does not include it).
2. **Install Print Component**: Use `install_print` to produce `print_ready`.
3. **Submit Installation**: Use `submit_installation` once `print_ready` is confirmed in `available_outputs`.

## Cautions
- Installing without verified prerequisites risks voiding the image. Ensure no missing dependencies exist before installation.
- Only install components necessary for the required output (`print_ready`). Avoid unnecessary installations that could trigger failures.
- Submit immediately once `print_ready` is achieved to avoid additional steps that may void the image.

Current observations and environment feedback always override this skill.