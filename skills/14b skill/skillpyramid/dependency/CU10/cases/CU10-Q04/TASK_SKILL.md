# Print Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component (print_ready) on a workstation where font, glyph, raster, runtime, and text components are already pre-installed.

## Possible Strategies
1. Use the `inspect` tool to confirm current available_outputs and verify that all prerequisites for Print are already satisfied.
2. Directly install the Print component using `install_print` if no dependencies are missing.
3. Submit the completed image using `submit_installation` once print_ready is confirmed.

## Retrieved Lessons
- From **dependency-cu10-cu10-r13**: Print installation may require prior components (runtime, glyph, font, text, raster), but these are already present in the starting_stock.
- From **component-installation-dependency-management**: Always verify prerequisites before installation to avoid voiding the image.

## Execution Checklist
1. **Inspect** the current state to confirm available_outputs contains: font_ready, glyph_ready, raster_ready, runtime_ready, text_ready (as stated in starting_stock).
2. If print_ready is not in available_outputs, execute `install_print` to add it.
3. **Submit** using `submit_installation` only after print_ready is explicitly listed in available_outputs.

## Cautions
- Do not attempt to install Print if prerequisites (runtime, glyph, font, text, raster) are missing—this will void the image.
- Work units are limited (11 available). Avoid redundant installations or unnecessary steps.
- If `inspect` reveals any missing prerequisites, this skill must be revised to address them before proceeding.

Current observations and environment feedback always override this skill.