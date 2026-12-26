# Export-Preview-Print Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export, Preview, and Print components on a workstation when Export is preloaded and Preview/Print are missing, using minimal calls and work units.

## Possible Strategies
Leverage preloaded Export, install missing Preview and Print components in sequence, then submit when all required outputs are ready. Reuse existing dependencies from starting_stock to avoid redundant installations.

## Retrieved Lessons
- **runtime-glyph-font-text-chain**: Confirms foundational dependencies (runtime, glyph, font, text) are already satisfied via starting_stock.
- **dependency-cu05-cu05-r11**: Suggests Preview installation may require raster and screen components, but these are not explicitly needed here.
- **dependency-cu05-cu05-r12**: Indicates Preview installation may require Layout, which is already present in starting_stock.
- **dependency-cu05-cu05-r01**: Shows Export installation sequence (text → layout → pdf → export), but Export is already present.

## Execution Checklist
1. **Inspect** to confirm current available_outputs and remaining work units.
2. **Install Preview** using `install_preview` if not already present in available_outputs.
3. **Install Print** using `install_print` if not already present in available_outputs.
4. **Submit** when all required outputs (export_ready, preview_ready, print_ready) are confirmed in available_outputs.

## Cautions
- Installing components with missing prerequisites voids the image. Ensure dependencies are met before installation.
- Avoid redundant installations of already-ready components (e.g., export_ready is already in starting_stock).
- Work units are limited (11 available). Prioritize efficient installations and avoid unnecessary steps.
- If Preview or Print installation fails due to missing prerequisites, inspect `episode_completed_operations` to identify unmet dependencies and address them before retrying.

Current observations and environment feedback always override this skill.