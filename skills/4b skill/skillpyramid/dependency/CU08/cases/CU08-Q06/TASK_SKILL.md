# Install Export, Preview, and Print

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export, Preview, and Print components to achieve their ready states in a minimal-number-of-calls workflow, leveraging existing resources and avoiding unnecessary installations.

## Possible Strategies
1. **Inspect** the current state to confirm which components are already ready.
2. **Install** missing components (Export, Preview, Print) in any order since they are independent.
3. **Submit** when all three requested outputs are confirmed as ready.

## Retrieved Lessons
- **install-single-component**: Install each component directly without requiring prior installations, as they are independent.
- **dependency-based-installation-sequence**: Though not strictly needed here, the principle of installing components in a verified order applies to ensure no prerequisites are missing.

## Execution Checklist
1. **Inspect** the available_outputs to confirm Export, Preview, and Print are not already ready.
2. **Install** the Export component using `install_export` if not already ready.
3. **Install** the Preview component using `install_preview` if not already ready.
4. **Install** the Print component using `install_print` if not already ready.
5. **Submit** the work image using `submit_installation` only when all three requested outputs (`export_ready`, `preview_ready`, `print_ready`) are confirmed as ready in `available_outputs`.

## Cautions
- **Avoid installing already ready components** to prevent voiding the image.
- **Check prerequisites** for each installation (though none are required for these components).
- **Conserve work units** by installing only missing components and avoiding redundant steps.
- **Submit only when all required outputs are ready** to ensure the work order is completed successfully.