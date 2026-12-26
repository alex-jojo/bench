# Preview and Print Installation Optimization

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components on a workstation with minimal calls, leveraging existing Font/Glyph/Runtime readiness from starting_stock.

## Possible Strategies
1. Verify starting_stock components (font, glyph, runtime) are already ready
2. Install Preview component if not already present
3. Install Print component if not already present
4. Submit when both preview_ready and print_ready are achieved

## Retrieved Lessons
- **Component Installation Dependency Management**: Ensures valid installation order and reuse of existing outputs. Always verify prerequisites before installation.
- **Print Installation Dependency Chain**: Highlights importance of verifying existing readiness before installation. Previous trajectories suggest Print may require sequential installation of multiple components, but this task only requires the final output.

## Execution Checklist
1. Use `inspect` to confirm starting_stock contains font_ready, glyph_ready, and runtime_ready
2. Check if preview_ready is in available_outputs:
   - If missing, execute `install_preview`
3. Check if print_ready is in available_outputs:
   - If missing, execute `install_print`
4. After both preview_ready and print_ready are confirmed in available_outputs, execute `submit_installation`

## Cautions
- Avoid installing unnecessary components beyond Preview and Print
- Ensure no dependencies exist between Preview/Print and other components not in starting_stock (e.g., layout_ready, raster_ready)
- Monitor work_units to avoid exceeding available resources (11 units available)
- If install_print fails due to missing prerequisites, consider whether intermediate components (layout, raster) need to be installed first

Current observations and environment feedback always override this skill.