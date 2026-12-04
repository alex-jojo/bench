# Preview and Print Installation Plan

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components on a workstation when starting stock contains font, glyph, layout, raster, runtime, screen, and text components.

## Possible Strategies
1. Verify starting_stock contains required prerequisites for Preview and Print
2. Install Preview component if not already ready
3. Install Print component if not already ready
4. Submit when both required outputs are ready

## Retrieved Lessons
- Use prerequisite validation to avoid image voiding (prerequisite-validation-sequential-dependency-management)
- Verify font/glyph/layout/raster/runtime dependencies are already satisfied (print-installation-prerequisite-check)
- Confirm Preview installation can proceed with existing components (dependency-cu08-cu08-r11)

## Execution Checklist
1. [inspect] Verify current available_outputs and work_units
2. If preview_ready not present:
   - [install_preview] Install Preview component
3. If print_ready not present:
   - [inspect] Check for missing prerequisites (e.g., export_ready)
   - Install any identified missing prerequisites
   - [install_print] Install Print component
4. [submit_installation] Submit when both preview_ready and print_ready are explicitly listed in available_outputs

## Cautions
- Installing components with missing prerequisites will void the image
- Must verify work_units availability before installation attempts
- Submit only when both required outputs are explicitly ready
- Avoid redundant installations that do not contribute to required outputs

Current observations and environment feedback always override this skill.