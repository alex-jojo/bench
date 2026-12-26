# Preview and Print Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components on a workstation where font, glyph, raster, runtime, screen, and text components are already preloaded

## Possible Strategies
1. Directly install Preview and Print components in sequence since no dependencies are required for these specific installations (based on Print Installation Prerequisites analysis)
2. Verify work units are sufficient for both installations
3. Submit immediately after both components are ready

## Retrieved Lessons
- From Print Installation Prerequisites: Direct installation of Print component is valid when no other dependencies are required
- From Component Installation with Dependency Chain: Verify existing components in starting_stock before installation
- From Export Readiness Sequence: Confirm no hidden dependencies exist for Preview/Print installation

## Execution Checklist
1. Confirm starting_stock contains: font_ready, glyph_ready, raster_ready, runtime_ready, screen_ready, text_ready
2. Install Preview component using install_preview (costs 1 work unit)
3. Install Print component using install_print (costs 1 work unit)
4. Verify both preview_ready and print_ready are in available_outputs
5. Submit installation using submit_installation (costs 0 work units)

## Cautions
- Ensure no hidden dependencies exist for Preview/Print installation (though current evidence suggests none are required)
- Verify work_units ≥ 2 before executing installations
- Do not install unrelated components that might conflict with existing outputs
- Submit only when both required outputs are explicitly confirmed

Current observations and environment feedback always override this skill.