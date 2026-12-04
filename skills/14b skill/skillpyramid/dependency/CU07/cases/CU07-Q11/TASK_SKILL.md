# Preview and Print Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components on a workstation where required prerequisites are already satisfied in the starting stock

## Possible Strategies
Install Preview and Print components sequentially using available installation tools, leveraging existing components in starting_stock to avoid redundant operations

## Retrieved Lessons
- component-installation-sequencing-with-prerequisite-validation: Ensures installations are only performed when prerequisites are satisfied
- dependency-cu07-cu07-r11: Confirms Preview installation can proceed with existing font/glyph/layout/runtime/screen/text components
- dependency-cu07-cu07-r13: Confirms Print installation can proceed with existing raster/runtime/text components

## Execution Checklist
1. Use inspect to confirm current available_outputs matches starting_stock (font_ready, glyph_ready, layout_ready, raster_ready, runtime_ready, screen_ready, text_ready)
2. Execute install_preview to produce preview_ready (requires no additional prerequisites beyond starting_stock)
3. Execute install_print to produce print_ready (requires no additional prerequisites beyond starting_stock)
4. Use submit_installation when both preview_ready and print_ready are confirmed in available_outputs

## Cautions
- Do not reinstall components already present in starting_stock (font, glyph, layout, raster, runtime, screen, text)
- Verify no hidden prerequisites exist for install_preview or install_print beyond what's documented in retrieved skills
- Submit only when both required outputs (preview_ready AND print_ready) are explicitly present in available_outputs

Current observations and environment feedback always override this skill.