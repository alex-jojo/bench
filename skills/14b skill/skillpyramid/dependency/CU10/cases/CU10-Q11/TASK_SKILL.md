# Preview and Print Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Component installation for workstation delivery requiring preview_ready and print_ready outputs

## Possible Strategies
Install only the required Preview and Print components in any order, then submit once both are ready. Verify prerequisites before installation to avoid image voiding.

## Retrieved Lessons
- dependency-cu10-cu10-r06: Verify no prerequisites are missing before installation (e.g., Preview failed when dependencies were unmet)
- dependency-cu10-cu10-r13: Print installation may have implicit dependencies (runtime, glyph, font, text, raster)
- dependency-cu10-cu10-r18: Screen installation requires layout_ready, which is already present in starting_stock

## Execution Checklist
1. Use `inspect` to confirm current available_outputs and verify that preview_ready and print_ready are not already present
2. Check if Preview installation has any unmet prerequisites (e.g., screen_ready is present, but other dependencies may exist)
3. Install Preview using `install_preview` if prerequisites are satisfied
4. Install Print using `install_print` (dependencies: runtime, glyph, font, text, raster - all already present in starting_stock)
5. Use `submit_installation` when both preview_ready and print_ready are confirmed in available_outputs

## Cautions
- Ensure no prerequisites are missing for Preview installation (use inspect to verify)
- Avoid installing components already present in starting_stock
- Monitor work_units consumption (11 available) to ensure sufficient resources for installation and submission
- If Preview installation fails, inspect to identify missing prerequisites before retrying

Current observations and environment feedback always override this skill.