# Install Export and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components in sequence to achieve the required outputs of `export_ready` and `print_ready`.

## Possible Strategies
Install the Export component first, then the Print component. Since there are no dependencies between them, either order is valid. Submit after both are confirmed as ready.

## Retrieved Lessons
- **Sequential Installation**: Follow the order of component installations to ensure all prerequisites are met (no missing components).
- **Dependency Management**: Confirm that each installation is valid (no missing prerequisites) before proceeding.
- **Submission Criteria**: Submit only when both required outputs are confirmed as ready.

## Execution Checklist
1. **Install Export Component**:
   - Use the `install_export` tool to install the Export component.
   - This produces `export_ready`, which is required for the workstation.

2. **Install Print Component**:
   - Use the `install_print` tool to install the Print component.
   - This produces `print_ready`, which is required for the workstation.

3. **Submit Installation**:
   - Use the `submit_installation` tool to submit the work image once both `export_ready` and `print_ready` are confirmed as available outputs.

## Cautions
- **Component Readiness**: Ensure neither `export_ready` nor `print_ready` is already present before installation, as installing a ready component voids the image.
- **Work Unit Constraints**: Each installation consumes one work unit. Verify sufficient work units are available (11 initially, 9 remaining after two installations).
- **Dependency Failures**: If a prerequisite is missing during installation, the image is voided. Install only missing components.
- **Order Independence**: While the order of installation is flexible, following a logical sequence (e.g., Export first) ensures clarity and avoids potential conflicts.

Current observations and environment feedback always override this skill.