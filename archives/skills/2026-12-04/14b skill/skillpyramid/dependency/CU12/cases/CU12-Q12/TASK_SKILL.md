# Preview and Print Validation Submission

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Installation-validation for workstations where preview_ready and print_ready are already present in starting_stock

## Possible Strategies
Verify that required outputs are already present in starting_stock, then submit without additional installations to minimize calls

## Retrieved Lessons
- dependency-cu12-cu12-r13 confirms Print requires Runtime, Glyph, Font, Text, and Raster - all of which are present in starting_stock
- dependency-cu12-cu12-r14 confirms Raster is a prerequisite for Print and is already available
- dependency-cu12-cu12-r06 validates that Glyph installation prerequisites (Runtime) are already satisfied

## Execution Checklist
1. Use inspect to confirm preview_ready and print_ready are in available_outputs
2. Verify that all dependencies for print_ready (raster_ready, runtime_ready, etc.) are already present
3. Submit installation using submit_installation when requirements are met

## Cautions
- Do not install new components when required outputs are already present
- Verify dependencies are satisfied by existing starting_stock components
- Submit immediately to avoid unnecessary work unit consumption

Current observations and environment feedback always override this skill.