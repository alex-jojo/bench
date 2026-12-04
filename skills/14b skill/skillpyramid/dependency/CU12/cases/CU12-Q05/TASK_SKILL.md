# Preview and Print Installation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Component installation for workstation delivery with preview_ready and print_ready outputs.

## Possible Strategies
Install required components in sequence leveraging existing font/glyph/runtime readiness, then submit when both are ready. Prioritize installing text and raster as prerequisites for both Preview and Print.

## Retrieved Lessons
- dependency-cu12-cu12-r13: Print requires runtime → glyph → font → text → raster sequence
- dependency-cu12-cu12-r11: Preview requires runtime → glyph → font → text → raster → screen sequence
- dependency-cu12-cu12-r06: Print may require additional untested prerequisites beyond basic components

## Execution Checklist
1. Inspect available_outputs to confirm current state (font_ready, glyph_ready, runtime_ready already present)
2. Install text_ready if not already present (required prerequisite for both Preview and Print)
3. Install raster_ready if not already present (required prerequisite for both Preview and Print)
4. Install screen_ready if not already present (specific prerequisite for Preview)
5. Install preview_ready using install_preview tool
6. Install print_ready using install_print tool
7. Submit when both preview_ready and print_ready are in available_outputs

## Cautions
- Avoid installing components with missing prerequisites (may void image)
- Track work_units consumption (5 units needed for text, raster, screen, preview, print installations)
- Verify all prerequisites are met before installing Preview or Print
- Do not assume dependencies between Preview/Print and other components not explicitly mentioned in required_output

Current observations and environment feedback always override this skill.