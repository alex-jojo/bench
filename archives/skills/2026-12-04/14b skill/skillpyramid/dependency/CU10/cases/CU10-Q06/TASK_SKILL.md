# Export, Preview, and Print Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export, Preview, and Print components on a workstation where font_ready, glyph_ready, and runtime_ready are already present in starting_stock

## Possible Strategies
1. Use inspect to verify current available_outputs and remaining resources
2. Install each target component (Export, Preview, Print) only after confirming prerequisites via prerequisite-verification-sequence
3. Submit once all required outputs (export_ready, preview_ready, print_ready) are explicitly ready

## Retrieved Lessons
- **prerequisite-verification-sequence**: Always verify component prerequisites before installation to avoid image voiding
- **dependency-cu10-cu10-r13**: Print installation may require runtime_ready, glyph_ready, font_ready, text_ready, and raster_ready
- **dependency-cu10-cu10-r02**: Export installation may require glyph_ready and font_ready (both already present)
- **dependency-cu10-cu10-r06**: Immediate submission after achieving required outputs avoids unnecessary steps

## Execution Checklist
1. **Inspect** current available_outputs and remaining resources to confirm:
   - font_ready, glyph_ready, runtime_ready are present
   - work_units ≥ 3 (1 per installation)
   - No conflicting installations in episode_completed_operations

2. **Verify Export prerequisites** using prerequisite-verification-sequence:
   - Confirm glyph_ready and font_ready are available
   - Install `install_export` if verification succeeds

3. **Verify Preview prerequisites** using prerequisite-verification-sequence:
   - Confirm no unmet dependencies (unknown dependencies require verification)
   - Install `install_preview` if verification succeeds

4. **Verify Print prerequisites** using prerequisite-verification-sequence:
   - Confirm runtime_ready, glyph_ready, font_ready are available
   - Install `install_print` if verification succeeds (may require additional dependencies like raster_ready)

5. **Submit** when all of export_ready, preview_ready, and print_ready are present in available_outputs

## Cautions
- Never install components without first verifying prerequisites via prerequisite-verification-sequence
- Avoid installing components with unmet dependencies (e.g., Print may require raster_ready not mentioned in starting_stock)
- Submit only when all required outputs are explicitly ready in available_outputs
- Respect work unit limits (11 available units in this task, 3 needed for installations)

Current observations and environment feedback always override this skill.