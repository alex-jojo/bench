# Install Print and Submit

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component (`print_ready`) using existing glyph/runtime foundation from starting_stock, then submit when print_ready is confirmed.

## Possible Strategies
1. Inspect available_outputs to confirm missing components
2. Install required dependencies in sequence: font → raster → print
3. Submit installation when print_ready is achieved

## Retrieved Lessons
- Use the runtime/glyph foundation from starting_stock without reinstalling
- Follow dependency chain: font → raster → print for print_ready
- Verify prerequisites before installation to avoid voiding the image

## Execution Checklist
1. **Inspect** available_outputs to confirm glyph_ready and runtime_ready are present (starting_stock)
2. **Install font** (install_font) to produce font_ready
3. **Install raster** (install_raster) to produce raster_ready
4. **Install print** (install_print) to produce print_ready
5. **Submit installation** (submit_installation) when print_ready is confirmed in available_outputs

## Cautions
- Ensure work_units (11 remaining) are sufficient for 3 installations (font, raster, print)
- Do not install components with missing prerequisites (e.g., install_print before font_ready/raster_ready)
- Verify all required outputs are available before submission
- No work units left prevents installation
- Installing already-ready components voids the image

Current observations and environment feedback always override this skill.