# Install Export and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components in sequence to achieve the required outputs `export_ready` and `print_ready` when both are not already available.

## Possible Strategies
Install the Export component first if not already ready, followed by the Print component. Submit the installation only after both components are confirmed as ready.

## Retrieved Lessons
- **sequential-component-installation-pattern**: Install components in order, ensuring prerequisites are met.
- **sequential-component-installation**: Validate dependencies and submit only when all required outputs are confirmed.

## Execution Checklist
1. **Inspect current state**: Use `inspect` to verify if `export_ready` and `print_ready` are already available in `available_outputs`.
2. **Install Export if missing**: If `export_ready` is not present, execute `install_export` to install the component.
3. **Install Print if missing**: After Export is installed, check if `print_ready` is available. If not, execute `install_print`.
4. **Submit when ready**: Confirm both `export_ready` and `print_ready` are in `available_outputs` before using `submit_installation`.

## Cautions
- Avoid installing components that are already ready, as this voids the image.
- Ensure work units are sufficient before attempting installations.
- If a prerequisite is missing during installation, the image is voided and the task ends immediately.
- Submit only when both required outputs are confirmed as ready.