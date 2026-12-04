# Print Installation Dependency Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component (`print_ready`) with validated dependencies using existing components from starting_stock

## Possible Strategies
Verify font, glyph, raster, and runtime components are available from starting_stock, then install Print directly since no additional prerequisites are required

## Retrieved Lessons
- dependency-cu03-cu03-r14: Confirms font/glyph/raster/runtime are prerequisites for print_ready
- prerequisite-dependency-management: Ensures proper sequencing and validation of dependencies

## Execution Checklist
1. Use `inspect` to confirm font_ready, glyph_ready, raster_ready, and runtime_ready are present in available_outputs from starting_stock
2. Execute `install_print` when dependencies are confirmed and work_units > 0
3. Submit using `submit_installation` when print_ready appears in available_outputs

## Cautions
- Do not install Print if any prerequisite components are missing
- Verify work_units > 0 before attempting installation
- Do not reorder dependencies from starting_stock
- Submit immediately when print_ready is achieved to avoid unnecessary calls

Current observations and environment feedback always override this skill.