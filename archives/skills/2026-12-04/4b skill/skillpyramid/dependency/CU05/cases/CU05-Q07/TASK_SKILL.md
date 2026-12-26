# Install Export and Print for Workstation Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components in the correct order to achieve the required outputs for workstation delivery, ensuring minimal calls and adherence to single-use installation rules.

## Possible Strategies
Install the Export component first, followed by the Print component, then submit the workstation once both are ready. This sequence ensures all prerequisites are met and avoids irreversible failures.

## Retrieved Lessons
- **sequential-component-installation-with-dependency-chains**: Install components in the correct order to avoid voiding the image.
- **dependency-cu05-cu05-r01**: Follow a validated sequence for component installations to ensure dependencies are met.
- **dependency-cu05-cu05-r03**: Install only the necessary components for the required output, avoiding redundant steps.

## Execution Checklist
1. **Inspect Current State**: Use `inspect` to confirm no prerequisites are missing and that work units are sufficient.
2. **Install Export Component**: Execute `install_export` to produce `export_ready`.
3. **Install Print Component**: Execute `install_print` to produce `print_ready`.
4. **Submit Workstation**: Use `submit_installation` only after both `export_ready` and `print_ready` are confirmed in `available_outputs`.

## Cautions
- Ensure no prerequisites are missing before installation; verify work units are sufficient for all actions.
- Installing a component that is already ready or with missing prerequisites voids the image and ends the order.
- Submit only when both required outputs are explicitly ready, regardless of remaining work units.