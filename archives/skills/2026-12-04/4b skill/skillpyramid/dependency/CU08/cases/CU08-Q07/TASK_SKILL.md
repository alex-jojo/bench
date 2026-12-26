# Install Export and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components to achieve the required outputs `export_ready` and `print_ready` when no other components are initially available.

## Possible Strategies
Install the Export and Print components in any order since they have no stated dependencies. Verify both are ready before submitting the workstation.

## Retrieved Lessons
- **sequential-component-installation-framework**: Prerequisite-driven sequencing is not required for Export and Print as they have no dependencies.
- **sequential-component-installation-schema**: Ordered installation procedure ensures components are installed only when needed.

## Execution Checklist
1. **Inspect** the current state to confirm no components are already ready.
2. **Install Export** using `install_export` to produce `export_ready`.
3. **Install Print** using `install_print` to produce `print_ready`.
4. **Submit** the workstation using `submit_installation` once both outputs are confirmed as ready.

## Cautions
- Avoid redundant installations by checking if a component is already ready before installing.
- Verify work units are available before installation attempts (each installation consumes one work unit).
- Ensure no missing prerequisites for either component, as installing a component with missing prerequisites voids the image.