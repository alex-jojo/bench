# Install Export and Print Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components to achieve the required outputs, ensuring all prerequisites are met and the workstation is ready for use.

## Possible Strategies
Install the Export and Print components in any order since they have no dependencies. Verify both are ready before submission.

## Retrieved Lessons
- **sequential-component-installation-with-dependency-chains**: No dependencies are required for Export or Print, so installation order is flexible.
- **dependency-cu05-cu05-r19**: Install components in the sequence required by the task, ensuring no prerequisites are missing.

## Execution Checklist
1. **Inspect Available Outputs**: Confirm that `export_ready` and `print_ready` are not already present in `available_outputs`.
2. **Install Export Component**: Use `install_export` if `export_ready` is not already available.
3. **Install Print Component**: Use `install_print` if `print_ready` is not already available.
4. **Submit Installation**: Use `submit_installation` only when both `export_ready` and `print_ready` are explicitly ready in `available_outputs`.

## Cautions
- Do not install components that are already ready, as this voids the image.
- Verify that sufficient work units are available before installation.
- Ensure no missing prerequisites are present during installation to avoid irreversible failure.
- Submit only when both required outputs are confirmed as ready, regardless of remaining work units.