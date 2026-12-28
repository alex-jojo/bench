# Install Export and Print

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components in the correct order to achieve the required outputs of `export_ready` and `print_ready`.

## Possible Strategies
1. **Inspect the current state** to confirm no prior installations.
2. **Install the Export component** using `install_export`.
3. **Install the Print component** using `install_print`.
4. **Submit the installation** once both components are ready.

## Retrieved Lessons
- **sequential-component-installation**: Ensures components are installed in the correct order.
- **dependency-cu07-cu07-r13**: Follows a standardized sequence for achieving `print_ready`.
- **dependency-cu07-cu07-r05**: Uses a shared installation pattern for standardized workflows.

## Execution Checklist
1. **Inspect** the current state to confirm no prior installations.
2. **Install Export** using `install_export`.
3. **Install Print** using `install_print`.
4. **Submit** the installation using `submit_installation` once both components are ready.

## Cautions
- Avoid installing components that are already ready to prevent voiding the image.
- Manage work units carefully to ensure sufficient resources for installation.
- Ensure no missing prerequisites when installing Print, even though dependencies are not explicitly defined in this task.
- Submit only when both `export_ready` and `print_ready` are confirmed.