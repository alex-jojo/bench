# Export-Preview-Print Installation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export, Preview, and Print components on a workstation with minimal calls when font, glyph, and runtime are preloaded

## Possible Strategies
Install required components in sequence using available work units, then submit when all targets are ready. Prioritize prerequisite validation to avoid image voiding.

## Retrieved Lessons
- dependency-cu03-cu03-r02: Ensures no redundant installations by checking starting_stock
- prerequisite-dependency-management: Validates installation order to avoid image voiding
- dependency-cu03-cu03-r14: Confirms Print installation can proceed with existing runtime_ready

## Execution Checklist
1. Inspect available_outputs to confirm starting_stock contains font_ready, glyph_ready, runtime_ready
2. Install raster_ready (prerequisite for Print) if not already present
3. Install print_ready using the sequence: glyph → font → raster → print
4. Install export_ready, ensuring all prerequisites are met (font, glyph, runtime)
5. Install preview_ready, ensuring all prerequisites are met
6. Submit when all required outputs (export_ready, preview_ready, print_ready) are confirmed in available_outputs

## Cautions
- Avoid installing components that are already ready
- Do not exceed available work_units (11) during installation
- Submit only when all required outputs are explicitly ready
- If any installation fails, inspect to identify missing prerequisites and address them before retrying

Current observations and environment feedback always override this skill.