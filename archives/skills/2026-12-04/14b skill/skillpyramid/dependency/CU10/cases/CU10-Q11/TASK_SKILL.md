# Preview and Print Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components on a workstation when they are missing from the starting_stock, ensuring all dependencies are met before installation

## Possible Strategies
Verify required outputs are missing, install Preview and Print in sequence, then submit when both are ready. Use prerequisite verification before each installation to avoid image voiding.

## Retrieved Lessons
- Print installation requires runtime, glyph, font, text, and raster components (dependency-cu10-cu10-r13)
- Prerequisite verification sequence ensures no missing dependencies before installation (prerequisite-verification-sequence)
- Components should only be installed if they are not already present in available_outputs (dependency-cu10-cu10-r05)

## Execution Checklist
1. [inspect] Confirm preview_ready and print_ready are missing from available_outputs
2. [install_preview] Install Preview component (requires no explicit prerequisites based on current evidence)
3. [install_print] Install Print component (requires runtime, glyph, font, text, and raster - all present in starting_stock)
4. [submit_installation] Submit when both preview_ready and print_ready are present in available_outputs

## Cautions
- Avoid installing components that are already ready (check available_outputs first)
- Verify no hidden prerequisites are unmet for Preview (current evidence suggests none are required)
- Submit only when both required outputs are fully ready
- Ensure work_units are available before installation attempts

Current observations and environment feedback always override this skill.