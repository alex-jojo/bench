# Install Export and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components to achieve the required outputs `export_ready` and `print_ready` with minimal calls, leveraging existing starting stock components.

## Possible Strategies
1. **Direct Installation**: Install `export_ready` and `print_ready` directly since their prerequisites are already satisfied by the starting stock.
2. **Prerequisite Check**: Use `inspect` to verify that no prerequisites are missing before installing each component.
3. **Sequential Installation**: Install components in order to avoid conflicts and ensure compliance with the single-use installation rule.

## Retrieved Lessons
- **dependency-cu10-cu10-r13**: Use target-focused installation patterns to ensure prerequisites are met before installing components.
- **dependency-cu10-cu10-r11**: Validate prerequisites for sequential installations to prevent voiding the image.

## Execution Checklist
1. **[inspect]**: Check available_outputs to confirm `export_ready` and `print_ready` are not already present.
2. **[install_export]**: Install the Export component if `export_ready` is not in available_outputs.
3. **[install_print]**: Install the Print component if `print_ready` is not in available_outputs.
4. **[submit_installation]**: Submit the work image when both `export_ready` and `print_ready` are confirmed in available_outputs.

## Cautions
- **Redundant Installation**: Do not install components that are already ready, as this voids the image.
- **Prerequisite Missing**: If a prerequisite is missing, the installation voids the image and ends the order.
- **Work Unit Allocation**: Ensure sufficient work units are available for each installation step.
- **Single-Use Rule**: Installing a component twice is invalid and voids the image.

Current observations and environment feedback always override this skill.