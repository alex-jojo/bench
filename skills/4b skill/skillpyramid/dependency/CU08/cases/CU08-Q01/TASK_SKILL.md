# Install Export and Preview

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Preview components to achieve their ready states, as they are not present in the starting stock and no dependencies are implied between them and existing components.

## Possible Strategies
Install the Export and Preview components directly since they are not in the starting stock and no dependencies are implied between them and existing components. Follow the single-component installation approach to avoid conflicts.

## Retrieved Lessons
- **install-single-component**: Install each component individually to achieve their ready states without unnecessary dependencies.
- **dependency-based-installation-sequence**: Install components in the order required by dependencies, but since no dependencies are implied here, install them directly.
- **dependency-cu08-cu08-r07**: Ensure no prerequisites are missing for the required components.

## Execution Checklist
1. **Check available_outputs**: Confirm that `export_ready` and `preview_ready` are not already present.
2. **Install Export**: Use `install_export` to install the Export component. This produces `export_ready`.
3. **Install Preview**: Use `install_preview` to install the Preview component. This produces `preview_ready`.
4. **Submit**: Use `submit_installation` when both `export_ready` and `preview_ready` are confirmed in `available_outputs`.

## Cautions
- Ensure no prerequisites are missing for the required components. Verify that installing these components does not conflict with existing installed components.
- If `preview_ready` requires additional components (e.g., `layout_ready`), install those first before attempting `preview_ready`.
- Submit only when both `export_ready` and `preview_ready` are confirmed as ready in `available_outputs`.

Current observations and environment feedback always override this skill.