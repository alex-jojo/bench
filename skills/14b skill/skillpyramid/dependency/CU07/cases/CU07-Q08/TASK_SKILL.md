# Export and Print Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Print components on a workstation when prerequisites are already satisfied, minimizing calls and work units.

## Possible Strategies
1. Use prerequisite validation to confirm dependencies are already met
2. Install Export and Print components in any order since prerequisites are satisfied
3. Submit when both required outputs are ready

## Retrieved Lessons
- From component-installation-sequencing-with-prerequisite-validation: Always validate prerequisites before installation to avoid image voiding
- From dependency-cu07-cu07-r01: Export installation can proceed when layout_ready and runtime_ready are already present
- From dependency-cu07-cu07-r13: Print installation can proceed when Runtime, Glyph, Font, Text, Layout, and Raster are already present

## Execution Checklist
1. [Inspect] Confirm available_outputs contains layout_ready, runtime_ready, font_ready, glyph_ready, text_ready, and raster_ready (already present in starting_stock)
2. [Install Export] Use install_export tool to produce export_ready (requires layout_ready which is already present)
3. [Install Print] Use install_print tool to produce print_ready (requires Runtime, Glyph, Font, Text, Layout, Raster which are all already present)
4. [Submit] Use submit_installation when both export_ready and print_ready are in available_outputs

## Cautions
- Never install components that are already ready to prevent image voiding
- Ensure work units are sufficient for installation attempts (11 available)
- Do not exceed remaining calls limit (13 available)
- Always verify prerequisites through inspection before installation
- Submit only when both required outputs are confirmed ready

Current observations and environment feedback always override this skill.