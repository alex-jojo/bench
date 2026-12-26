# Install Export and Preview for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Preview components in the correct order to meet the task's requirements, ensuring all prerequisites are met and resources are used efficiently.

## Possible Strategies
1. **Install Export first** if not already ready, as it is a direct requirement.
2. **Install Layout** before Preview, as Preview depends on Layout_ready (confirmed via dependency rules).
3. **Install Preview** after Layout is ready.
4. **Submit** once both Export and Preview are ready.

## Retrieved Lessons
- **dependency-cu02-cu02-r08**: Ensure prerequisites are met before installation.
- **dependency-cu02-cu02-r11**: Follow dependency-ordered installation for Preview.
- **dependency-cu02-cu02-r06**: Install only required components to save resources.

## Execution Checklist
1. **Inspect** the current state to check if `export_ready` and `preview_ready` are already present.
2. If `export_ready` is not present:
   - **Install** `install_export` to produce `export_ready`.
3. If `layout_ready` is not present (required for Preview):
   - **Install** `install_layout` to produce `layout_ready`.
4. If `preview_ready` is not present:
   - **Install** `install_preview` to produce `preview_ready`.
5. **Submit** the installation once both `export_ready` and `preview_ready` are confirmed.

## Cautions
- **Prerequisite Check**: Always verify that all required components (e.g., `layout_ready`) are installed before attempting to install Preview.
- **Resource Efficiency**: Avoid unnecessary installations to preserve work units and release candidates.
- **Single-Use Rule**: Installing a component that is already ready or with missing prerequisites voids the image. Ensure all dependencies are met before installation.
- **Order Sensitivity**: Install components in the correct order (Export → Layout → Preview) to avoid failures.

Current observations and environment feedback always override this skill.