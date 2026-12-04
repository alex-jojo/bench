# Install Export, Preview, and Print Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Component installation sequence for Export, Preview, and Print when font, glyph, and runtime are already available.

## Possible Strategies
Install components in dependency-compliant order leveraging pre-installed font/glyph/runtime. Prioritize installation of text and raster as prerequisites for both Preview and Print, then proceed with final components.

## Retrieved Lessons
- Print requires runtime, glyph, font, text, and raster (dependency-cu12-cu12-r13)
- Preview requires text, raster, and screen after runtime, glyph, and font (dependency-cu12-cu12-r11)
- Glyph requires runtime (dependency-cu12-cu12-r05)

## Execution Checklist
1. Confirm current state via inspect to verify font_ready, glyph_ready, runtime_ready are present
2. Install Export (no known prerequisites)
3. Install Text (required for Preview and Print)
4. Install Raster (required for Preview and Print)
5. Install Screen (required for Preview)
6. Install Preview (after text, raster, screen)
7. Install Print (after text, raster)
8. Submit when all required outputs (export_ready, preview_ready, print_ready) are ready

## Cautions
- Avoid installing components with missing prerequisites (may void image)
- Verify through inspection before installing
- Do not assume dependencies not explicitly stated in rules
- Prioritize submission when all targets are ready to minimize calls

Current observations and environment feedback always override this skill.