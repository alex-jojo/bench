# Install Export, Preview, and Print Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export, Preview, and Print components to meet the required output criteria, ensuring all necessary components are ready for use.

## Possible Strategies
1. **Inspect the current state** to verify which components are already ready.
2. **Install missing components** in any order since they have no dependencies.
3. **Submit** once all required outputs are confirmed as ready.

## Retrieved Lessons
- **sequential-component-installation-with-dependency-chains**: Install components in a defined sequence, ensuring dependencies are resolved before each step.
- **dependency-cu10-cu10-r01**: Install components in order to ensure the final output is valid.
- **dependency-cu10-cu10-r14**: Verify starting stock and avoid installing components that are already ready.

## Execution Checklist
1. **Inspect** the current workstation to check available_outputs and remaining resources.
2. **Install Export** if `export_ready` is not present in `available_outputs`.
3. **Install Preview** if `preview_ready` is not present in `available_outputs`.
4. **Install Print** if `print_ready` is not present in `available_outputs`.
5. **Submit** the installation when all required outputs (`export_ready`, `preview_ready`, `print_ready`) are confirmed as ready in `available_outputs`.

## Cautions
- Do not install components that are already ready, as this voids the image and ends the order.
- Ensure work units are available for each installation.
- If an installation fails due to missing prerequisites, the image is permanently voided.
- Verify that all required outputs are explicitly present in `available_outputs` before submission.