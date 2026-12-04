# Export and Print Installation Verification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Print components on a workstation with sequential dependency validation to avoid image voiding.

## Possible Strategies
1. Use prerequisite validation to confirm dependencies for Export and Print
2. Install components in dependency-compliant order
3. Submit when both required outputs are ready

## Retrieved Lessons
- **prerequisite-validation-sequential-dependency-management**: Validate dependencies before installation to avoid image voiding
- **print-installation-prerequisite-check**: Verify Print's prerequisites are satisfied before installation
- **component-installation-prerequisite-management**: Manage sequential dependencies to ensure valid installation order

## Execution Checklist
1. **Inspect** current available_outputs and resources to confirm:
   - Starting_stock contains: font_ready, glyph_ready, layout_ready, raster_ready, runtime_ready, text_ready
   - Export_ready and Print_ready are not present
   - Work_units (11) and release_candidates (1) are available

2. **Validate dependencies** for Export and Print using shared prerequisite validation process:
   - Check if layout_ready (already present) satisfies Export's prerequisites
   - Check if layout_ready/raster_ready (already present) satisfy Print's prerequisites
   - Use `inspect` to confirm no missing dependencies

3. **Install Export** using `install_export` if prerequisites are satisfied

4. **Install Print** using `install_print` if prerequisites are satisfied

5. **Submit** using `submit_installation` when both export_ready and print_ready are explicitly listed in available_outputs

## Cautions
- Installing components with missing prerequisites will void the image
- Always verify available_outputs and resources before installation
- Do not install components that are already ready
- If dependency validation fails, use shared prerequisite validation process to identify and resolve missing components
- Avoid redundant installations that do not contribute to required outputs

Current observations and environment feedback always override this skill.