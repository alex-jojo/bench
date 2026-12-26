# Print Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component (print_ready) when runtime and glyph prerequisites are already satisfied, respecting dependency chains and minimizing resource usage.

## Possible Strategies
1. Verify existing prerequisites (glyph and runtime) from starting_stock
2. Install missing dependencies (font, text, raster) in sequence if required by print_ready
3. Install Print component once all prerequisites are satisfied
4. Submit immediately when print_ready is achieved

## Retrieved Lessons
- From **dependency-cu10-cu10-r13**: Print requires runtime, glyph, font, text, and raster in sequence. Even if runtime and glyph are present, font, text, and raster must be installed before print.
- From **component-installation-dependency-management**: Always verify prerequisites before installation to avoid irreversible failures.
- From **dependency-cu10-cu10-r08**: Submit immediately when the required output is complete to avoid unnecessary installations.

## Execution Checklist
1. Confirm glyph_ready and runtime_ready are present in starting_stock
2. Check available_outputs for font_ready, text_ready, and raster_ready
3. If missing, install in sequence: install_font → install_text → install_raster
4. After all prerequisites are ready, install_print
5. Submit_installation when print_ready is confirmed in available_outputs

## Cautions
- Never install a component with unmet prerequisites (will void the image)
- Submit only when all required outputs are explicitly ready
- Avoid redundant installations that do not contribute to the target output
- Respect work unit limitations (11 available) and remaining calls (13)

Current observations and environment feedback always override this skill.