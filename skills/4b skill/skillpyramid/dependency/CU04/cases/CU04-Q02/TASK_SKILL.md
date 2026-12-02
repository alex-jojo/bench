# Install Export for Required Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export component to achieve the required output `export_ready`, ensuring no unnecessary installations and proper resource management.

## Possible Strategies
1. **Inspect Current State**: Verify if `export_ready` is already available in the starting stock or has been installed previously.
2. **Install Export**: Use the dedicated `install_export` tool to install the component if it is not already ready.
3. **Submit Workstation**: Finalize the work order once `export_ready` is confirmed.

## Retrieved Lessons
- **sequential-component-installation-pattern**: Follow a validated sequence of installations to achieve the required output.
- **dependency-cu04-cu04-r08**: Install only missing components needed for the required output, avoiding unnecessary installations.

## Execution Checklist
1. **Inspect Work Image**: Use `inspect` to confirm available outputs and remaining resources. The starting stock already includes `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready`, but `export_ready` is not present.
2. **Install Export Component**: Execute `install_export` to install the locked Export component. This action produces `export_ready`.
3. **Submit Workstation**: Once `export_ready` is confirmed in `available_outputs`, use `submit_installation` to finalize the work order.

## Cautions
- **Prerequisite Check**: Ensure no prerequisites are missing before installing `export_ready`. The rules prohibit installing a component with missing prerequisites, which voids the image.
- **Work Unit Management**: Confirm sufficient work units (11 available initially) are allocated for the installation. Installing `export_ready` consumes one work unit.
- **Single-Use Installation**: Installing `export_ready` is a single-use action. If it is already ready, installation voids the image. However, since `export_ready` is not in the starting stock, installation is necessary.
- **Submission Timing**: Submit only when `export_ready` is confirmed in `available_outputs`. Premature submission may result in failure.

Current observations and environment feedback always override this skill.