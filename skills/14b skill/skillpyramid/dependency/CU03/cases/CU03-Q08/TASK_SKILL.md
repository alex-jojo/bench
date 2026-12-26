# Export and Print Installation with Prerequisites

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Print components on a workstation with runtime-dependent prerequisites already satisfied

## Possible Strategies
Install required components in dependency-ordered sequence using available resources while avoiding redundant installations of already-present components

## Retrieved Lessons
- sequential-component-installation-with-runtime-prerequisites: Manages installation sequences with runtime dependencies
- component-installation-prerequisite-sequence: Ensures proper ordering based on dependency relationships
- dependency-cu03-cu03-r14: Handles dependency-ordered component installation patterns

## Execution Checklist
1. **Inspect** available_outputs to confirm starting_stock components (font_ready, glyph_ready, layout_ready, raster_ready, runtime_ready, text_ready) are already present
2. **Install Export** component using install_export if export_ready is not already present
3. **Install Print** component using install_print if print_ready is not already present
4. **Submit** using submit_installation when both export_ready and print_ready are confirmed in available_outputs

## Cautions
- Avoid installing components already present in starting_stock
- Ensure sufficient work_units remain for required installations (current work_units: 11)
- Verify no prerequisites are missing before installing target components (runtime_ready is already present)
- Do not install unrelated components like PDF or Preview which may have unmet dependencies

Current observations and environment feedback always override this skill.