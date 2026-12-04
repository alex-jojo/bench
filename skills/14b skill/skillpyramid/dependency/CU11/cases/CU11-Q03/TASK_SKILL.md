# Print Installation Dependency Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Component installation with dependency validation for achieving print_ready output

## Possible Strategies
1. Use inspect to validate current available outputs and resource status
2. Install missing dependencies in required sequence (runtime → glyph → font → text → raster → print)
3. Submit immediately when print_ready is achieved

## Retrieved Lessons
- From dependency-cu11-cu11-r13: Print requires sequential installation of runtime, glyph, font, text, and raster as prerequisites
- From component-installation-with-dependency-chain-validation: Must validate prerequisites before installation to avoid image voiding
- From dependency-cu11-cu11-r14: Starting stock already contains runtime_ready and glyph_ready

## Execution Checklist
1. [Inspect] Check available_outputs to confirm current status of:
   - runtime_ready (already present)
   - glyph_ready (already present)
   - font_ready (may be missing)
   - text_ready (may be missing)
   - raster_ready (may be missing)

2. [Install dependencies in sequence] If any of font, text, or raster are missing:
   - Install_font (produces font_ready)
   - Install_text (produces text_ready)
   - Install_raster (produces raster_ready)

3. [Install Print] Execute install_print (produces print_ready) only after all prerequisites are confirmed

4. [Submit] Use submit_installation when print_ready is in available_outputs

## Cautions
- Installing print_ready without required dependencies (font, text, raster) will void the image
- Work units must be available for each installation attempt
- Submission must only occur when print_ready is explicitly available in available_outputs
- Do not reinstall components already present in starting_stock (runtime, glyph)

Current observations and environment feedback always override this skill.