# Export and Print Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Print components on a workstation when they are missing from the starting stock, ensuring minimal calls and proper dependency verification.

## Possible Strategies
1. Verify that export_ready and print_ready are not already present in starting_stock
2. Install Export component using install_export tool
3. Install Print component using install_print tool
4. Submit when both outputs are ready

## Retrieved Lessons
- Print installation requires verification of dependencies (runtime, glyph, font, text, raster) which are already present in starting_stock
- Prerequisite verification sequence confirms dependencies are met before installation
- Immediate submission after achieving required outputs avoids unnecessary steps

## Execution Checklist
1. Use inspect tool to confirm export_ready and print_ready are not in available_outputs
2. Execute install_export to produce export_ready (costs 1 work unit)
3. Execute install_print to produce print_ready (costs 1 work unit)
4. Use submit_installation when both export_ready and print_ready are present in available_outputs

## Cautions
- Installing components with missing prerequisites voids the image (ensure dependencies are verified)
- Work units are limited - prioritize only required outputs (export_ready and print_ready)
- Do not install components already present in starting_stock (font_ready, glyph_ready, etc.)
- Submit only when both required outputs are confirmed ready

Current observations and environment feedback always override this skill.