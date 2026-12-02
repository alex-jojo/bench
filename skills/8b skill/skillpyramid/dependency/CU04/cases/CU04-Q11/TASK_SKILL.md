# Preview and Print Installation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components to meet the target output requirements while validating prerequisites from starting_stock.

## Possible Strategies
1. Install missing components in the required order while validating prerequisites from starting_stock
2. Use available work units efficiently for installation and submission
3. Submit only when both preview_ready and print_ready are explicitly listed in available_outputs

## Retrieved Lessons
- **Preview Prerequisite**: Requires layout_ready (already present in starting_stock) as per dependency-cu04-cu04-r12
- **Component Order**: Independent installations can be reordered if dependencies are satisfied (from dependency-cu04-cu04-r08)
- **Single-Use Constraint**: Installing duplicate components or with missing prerequisites voids the image (from dependency-cu04-cu04-r15)

## Execution Checklist
- **State Check**: Confirm starting_stock contains font_ready, glyph_ready, layout_ready, pdf_ready, raster_ready, runtime_ready, screen_ready, text_ready
- **Install Preview**: Execute install_preview when layout_ready is available
- **Install Print**: Execute install_print after preview_ready is confirmed
- **Submission**: Use submit_installation only when both preview_ready and print_ready are in available_outputs

## Cautions
- Installing duplicate components (e.g., re-installing preview/print) voids the image
- Missing prerequisites for print_ready (e.g., screen_ready) could cause failure
- Work units are limited (11 available); prioritize critical installations
- Submission fails if either preview_ready or print_ready is missing

Current observations and environment feedback always override this skill.