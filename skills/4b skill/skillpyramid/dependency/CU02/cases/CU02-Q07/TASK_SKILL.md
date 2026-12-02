# Install Export and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components to achieve the required outputs `export_ready` and `print_ready` with minimal steps, adhering to resource constraints.

## Possible Strategies
1. Install `install_export` to produce `export_ready`.
2. Install `install_print` to produce `print_ready`.
3. Submit the installation once both components are ready.

## Retrieved Lessons
- Use atomic installation steps from `installation-sequence-with-dependency-constraints` for minimal, dependency-free installations.
- Leverage `install_export` and `install_print` directly since they have no prerequisites beyond the initial state.

## Execution Checklist
1. **Install Export**: Use `install_export` to produce `export_ready`. This consumes one release candidate and one work unit.
2. **Install Print**: Use `install_print` to produce `print_ready`. This consumes another release candidate and another work unit.
3. **Submit**: Once both components are ready, use `submit_installation` to finalize the work order.

## Cautions
- **Resource Constraints**: Only one release candidate is available. Installing both components may exceed this limit, leading to failure. Ensure the system allows shared use of the release candidate if possible.
- **Order Independence**: The order of installation (Export first or Print first) does not affect the outcome.
- **Work Unit Management**: Monitor work units to avoid exhausting them before completion.
- **Prerequisite Check**: Confirm no other components are required beyond `export_ready` and `print_ready`.

Current observations and environment feedback always override this skill.