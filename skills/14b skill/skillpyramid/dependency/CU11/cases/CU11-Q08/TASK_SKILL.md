# Export and Print Installation Optimization

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Component-installation-optimization for delivering a workstation with Export and Print components ready, leveraging existing starting_stock components to minimize resource consumption.

## Possible Strategies
1. Validate dependencies for Export and Print using inspection
2. Install Export first (which depends on Layout, already satisfied)
3. Install Print (prerequisites not explicitly identified but assumed satisfied)
4. Submit only when both required outputs are confirmed

## Retrieved Lessons
- From component-installation-prerequisite-management: Always validate dependencies before installation to avoid irreversible image void
- From dependency-cu11-cu11-r02: Export requires Layout as a prerequisite (already satisfied in starting_stock)
- From system-component-installation-framework: Submit only when all required outputs are explicitly confirmed in available_outputs

## Execution Checklist
1. Use inspect to confirm starting_stock contains layout_ready (already confirmed)
2. Execute install_export to produce export_ready (no prerequisites missing)
3. Execute install_print to produce print_ready (no explicit prerequisites identified in current context)
4. Use inspect to verify both export_ready and print_ready are in available_outputs
5. Execute submit_installation when both required outputs are confirmed

## Cautions
- Do not reinstall components already present in starting_stock (font, glyph, layout, raster, runtime, text)
- Verify Export's prerequisite (Layout) is present before installation
- For Print, ensure no unmet prerequisites exist despite lack of explicit documentation
- Submit only when both export_ready and print_ready are explicitly confirmed in available_outputs

Current observations and environment feedback always override this skill.