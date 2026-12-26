# Export and Print Installation Strategy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Print components on a workstation when they are not already present in starting_stock, using minimal calls and avoiding image voiding through dependency validation.

## Possible Strategies
1. Verify export_ready and print_ready are not already present in starting_stock
2. Install Export component directly if no dependencies are missing
3. Install Print component directly if no dependencies are missing
4. Submit when both required outputs are confirmed

## Retrieved Lessons
- From component-installation-dependency-management: Always validate component readiness before installation to avoid irreversible image voiding
- From dependency-cu05-cu05-r14: Print installation may have implicit prerequisites already satisfied by starting_stock components like runtime_ready
- From dependency-cu05-cu05-r01: Export installation likely has no dependencies given starting_stock contains runtime_ready, glyph_ready, font_ready, text_ready, and layout_ready

## Execution Checklist
1. Use inspect to confirm export_ready and print_ready are not already present in available_outputs
2. Install Export component via install_export if missing (no prerequisites required based on starting_stock)
3. Install Print component via install_print if missing (prerequisites likely satisfied by starting_stock)
4. Use inspect to verify both export_ready and print_ready are present in available_outputs
5. Submit installation via submit_installation when both required outputs are confirmed

## Cautions
- Do not assume dependencies between components; always verify readiness first
- Avoid installing components already present in starting_stock
- Monitor work_units to ensure sufficient resources for both installations
- If any installation fails, immediately submit without further attempts to avoid image voiding

Current observations and environment feedback always override this skill.