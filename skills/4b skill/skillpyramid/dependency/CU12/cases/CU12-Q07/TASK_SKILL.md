# Install Export and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components in the correct sequence to achieve the required outputs, ensuring no irreversible failures occur during installation.

## Possible Strategies
1. **Inspect** the current state to confirm no conflicting components are already installed.
2. **Install Export** first, as it is a standalone component with no prerequisites.
3. **Install Print** after Export, ensuring all prerequisites are met (e.g., required resources or components).
4. **Submit** the workstation only when both components are confirmed as ready.

## Retrieved Lessons
- **Sequential Dependency Management**: Install components in a defined order to satisfy dependencies (e.g., Install Export before Print).
- **Component-Specific Installation**: Export can be installed independently, while Print may require unverified prerequisites.
- **Resource Optimization**: Preserve work units by avoiding redundant installations.

## Execution Checklist
1. **Inspect** the current state using `inspect` to verify available outputs and remaining resources.
2. **Install Export** using `install_export` to produce `export_ready`.
3. **Verify** that `export_ready` is in `available_outputs`.
4. **Install Print** using `install_print` to produce `print_ready`.
5. **Confirm** that `print_ready` is in `available_outputs`.
6. **Submit** the workstation using `submit_installation` when both `export_ready` and `print_ready` are ready.

## Cautions
- Avoid installing unnecessary components to preserve work units.
- Ensure installations are performed in a valid order to prevent voiding the image.
- If `print_ready` fails, recheck prerequisites (e.g., unlisted components or resource constraints) before retrying.
- Submit only when all required outputs are confirmed as ready.