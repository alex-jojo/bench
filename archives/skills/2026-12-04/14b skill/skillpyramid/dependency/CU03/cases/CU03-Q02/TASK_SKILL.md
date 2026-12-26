# Export Installation Dependency Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export component on a workstation when all required prerequisites are already present in the starting stock

## Possible Strategies
Verify starting_stock contains all Export prerequisites (font, glyph, runtime, text), install Export directly since no missing dependencies, submit when export_ready is achieved

## Retrieved Lessons
- prerequisite-dependency-management: Validate installation order to prevent image voiding
- dependency-cu03-cu03-r02: Export installation requires font, glyph, runtime, text which are already present in starting_stock

## Execution Checklist
1. Use inspect to confirm available_outputs contains font_ready, glyph_ready, runtime_ready, text_ready from starting_stock
2. Execute install_export to produce export_ready
3. Verify export_ready is present in available_outputs
4. Execute submit_installation when all required outputs are confirmed

## Cautions
Ensure no hidden prerequisites for Export exist beyond those explicitly listed in starting_stock; avoid installing components that would void the image if prerequisites are missing. With no work units left, installation has no effect. Submit only when export_ready is explicitly confirmed in available_outputs.

Current observations and environment feedback always override this skill.