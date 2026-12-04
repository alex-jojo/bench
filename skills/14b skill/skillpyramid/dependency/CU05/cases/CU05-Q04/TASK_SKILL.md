# Print Installation with Preexisting Dependencies

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component (print_ready) when foundational dependencies (font, glyph, raster, runtime, text) are already present in the starting stock, minimizing work unit consumption.

## Possible Strategies
Leverage pre-existing dependencies from starting_stock to directly install Print component using install_print tool, then submit when print_ready is available.

## Retrieved Lessons
- **runtime-glyph-font-text-chain**: Confirms font_ready, glyph_ready, and text_ready are already present in starting_stock
- **dependency-cu05-cu05-r14**: Demonstrates Print installation can proceed with reused base dependencies without redundant installations

## Execution Checklist
1. Verify starting_stock contains: font_ready, glyph_ready, raster_ready, runtime_ready, text_ready
2. Check available_outputs does not already contain print_ready
3. Execute install_print to produce print_ready
4. Confirm print_ready appears in available_outputs
5. Execute submit_installation when print_ready is available

## Cautions
- Do not install Print if prerequisites are missing (though they are present here)
- Avoid unnecessary installations that would consume work units
- Ensure submission only occurs when print_ready is explicitly available
- Installing Print when dependencies are missing will void the image

Current observations and environment feedback always override this skill.