# Export and Print Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Print components on a workstation where font, glyph, layout, raster, runtime, and text components are already preloaded.

## Possible Strategies
1. Validate that layout_ready (already present in starting_stock) satisfies Export's prerequisite
2. Install Export component directly since all prerequisites are met
3. Install Print component directly (no documented prerequisites)
4. Submit when both export_ready and print_ready are confirmed

## Retrieved Lessons
- From component-installation-dependency-validation-and-ordering: Always validate component dependencies before installation
- From dependency-cu01-cu01-r02: Export requires layout_ready as a prerequisite (already satisfied)
- From dependency-cu01-cu01-r01: Sequential installation patterns can be reused when dependencies are confirmed

## Execution Checklist
1. Confirm layout_ready is present in available_outputs (already true per starting_stock)
2. Execute install_export (produces export_ready)
3. Execute install_print (produces print_ready)
4. Verify both export_ready and print_ready are in available_outputs
5. Execute submit_installation when both required outputs are ready

## Cautions
- Never install components with unmet prerequisites (e.g., Export without layout_ready)
- Always reuse existing outputs from starting_stock to minimize calls
- Submit immediately after achieving required outputs to avoid unnecessary installations
- Verify that no other dependencies exist for Print component (not explicitly documented)

Current observations and environment feedback always override this skill.