# Export-Preview-Print Installation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components with prerequisite validation when Export is already present in the starting stock

## Possible Strategies
1. Verify current state using inspect
2. Install only missing required components (Preview and Print)
3. Follow dependency management patterns from retrieved skills
4. Submit when all required outputs are confirmed

## Retrieved Lessons
- Print requires sequential installation of glyph → font → raster → print (dependency-cu03-cu03-r14)
- Raster requires glyph, font, text, layout prerequisites (dependency-cu03-cu03-r16)
- Dependency validation must be performed before installation (dependency-cu03-cu03-r09)

## Execution Checklist
1. Confirm export_ready is already present in starting_stock
2. Check if preview_ready is missing - if yes, install_preview
3. Check if print_ready is missing:
   a. Verify raster_ready is present (install_raster if missing)
   b. Install_print when raster_ready is confirmed
4. Submit when all required outputs (export_ready, preview_ready, print_ready) are confirmed in available_outputs

## Cautions
- Installing components with missing prerequisites will void the image
- Must verify current state before installing to avoid redundant operations
- Submit only when all required outputs are confirmed ready
- Raster is a prerequisite for print even though it's not in the required_output

Current observations and environment feedback always override this skill.