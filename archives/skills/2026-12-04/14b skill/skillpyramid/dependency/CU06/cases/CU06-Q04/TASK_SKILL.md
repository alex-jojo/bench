# Print Installation Dependency Fulfillment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component (print_ready) when all prerequisites are already present in the starting stock, minimizing calls by avoiding redundant installations.

## Possible Strategies
1. Confirm that all required dependencies for Print are already present in starting_stock (font_ready, glyph_ready, layout_ready, raster_ready, runtime_ready, text_ready).
2. Directly install the Print component using `install_print`.
3. Submit immediately after achieving `print_ready` via `submit_installation`.

## Retrieved Lessons
- **dependency-cu06-cu06-r14**: Confirms that Print requires prerequisites like layout_ready and raster_ready, which are already present in starting_stock.
- **sequential-prerequisite-fulfillment-and-immediate-submission-for-component-installation**: Emphasizes installing only necessary components and submitting immediately upon achieving the target.

## Execution Checklist
1. **Verify Starting Stock**: Confirm that font_ready, glyph_ready, layout_ready, raster_ready, runtime_ready, and text_ready are already present (as per starting_stock).
2. **Install Print**: Use `install_print` to produce `print_ready`. This is valid because all prerequisites are already satisfied.
3. **Submit Immediately**: Once `print_ready` is confirmed in available_outputs, use `submit_installation` to end the work order.

## Cautions
- Do not install components already present in starting_stock (e.g., font, glyph, layout, raster, runtime, text).
- Ensure work_units are available before installation (11 units available here).
- Submit immediately after achieving `print_ready` to avoid unnecessary calls or invalid actions.

Current observations and environment feedback always override this skill.