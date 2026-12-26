# Print Installation Sequence Management

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Achieve print_ready by installing the Print component after validating dependencies through sequence management

## Possible Strategies
1. Confirm starting_stock contains required dependencies (font, glyph, layout, raster, runtime, text)
2. Execute install_print if valid
3. Submit when print_ready is achieved

## Retrieved Lessons
- From dependency-cu07-cu07-r14: Print installation requires Glyph, Font, Text, and Layout components to be present in available_outputs
- From dependency-cu07-cu07-r08: Must use sequence management to validate installation order and avoid image voiding
- From dependency-cu07-cu07-r05: Must verify prerequisites are already available in starting_stock before installation

## Execution Checklist
1. Use inspect to confirm available_outputs contains font_ready, glyph_ready, layout_ready, raster_ready, runtime_ready, text_ready from starting_stock
2. Execute install_print if all dependencies are confirmed
3. Wait for print_ready to appear in available_outputs
4. Execute submit_installation when print_ready is confirmed

## Cautions
- Avoid installing Print if any required dependencies are missing from available_outputs
- Ensure no duplicate installations of components already in starting_stock
- Validate sequence against potential hidden dependencies not explicitly documented
- Maintain sufficient work_units (minimum 1 unit required for installation)

Current observations and environment feedback always override this skill.