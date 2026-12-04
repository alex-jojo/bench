# Print Component Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component (print_ready) when all prerequisites are already satisfied in the starting_stock, using minimal calls and work units.

## Possible Strategies
1. Inspect the current image to confirm all prerequisites (font_ready, glyph_ready, layout_ready, raster_ready, runtime_ready, text_ready) are already present in starting_stock.
2. Directly install the Print component if no prerequisites are missing.
3. Submit the work order once print_ready is confirmed.

## Retrieved Lessons
- **component-installation-sequencing-with-prerequisite-validation**: Confirms the need to validate prerequisites before installation. In this case, all required components are already in starting_stock.
- **dependency-cu07-cu07-r13**: Suggests Print requires Runtime, Glyph, Font, Text, Layout, and Raster, all of which are already present in starting_stock.
- **dependency-cu07-cu07-r06**: Highlights the risk of installing components with unmet prerequisites. Here, all prerequisites are satisfied.

## Execution Checklist
1. **Inspect** the current available_outputs to confirm font_ready, glyph_ready, layout_ready, raster_ready, runtime_ready, and text_ready are already present (as stated in starting_stock).
2. **Install Print** using `install_print` if it is not already ready (no evidence of prior installation).
3. **Submit** using `submit_installation` once print_ready is confirmed in available_outputs.

## Cautions
- Installing Print without confirming all prerequisites will void the image.
- Do not reinstall components already present in starting_stock (e.g., font, glyph, layout, raster, runtime, text).
- Limited work_units (11) require efficient execution; avoid redundant actions.

Current observations and environment feedback always override this skill.