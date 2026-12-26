# Export and Print Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components on a workstation where font, glyph, layout, raster, runtime, and text are already preloaded, ensuring required outputs (export_ready AND print_ready) are achieved with minimal calls.

## Possible Strategies
1. Verify Export and Print are not already ready in starting_stock.
2. Install Export using install_export (prerequisites already met via starting_stock).
3. Install Print using install_print (prerequisite raster_ready already present).
4. Submit when both export_ready and print_ready are confirmed.

## Retrieved Lessons
- **runtime-installation-prerequisite**: Confirms Runtime is already installed as required foundation.
- **dependency-cu02-cu02-r08**: Suggests Layout is already present as prerequisite.
- **dependency-cu02-cu02-r16**: Confirms Raster is already available as prerequisite for Print.

## Execution Checklist
1. Use `inspect` to confirm starting_stock contains font_ready, glyph_ready, layout_ready, raster_ready, runtime_ready, text_ready (already confirmed per task instruction).
2. Check if export_ready is present in available_outputs. If not, execute `install_export`.
3. Check if print_ready is present in available_outputs. If not, execute `install_print`.
4. Use `inspect` to verify both export_ready and print_ready are available.
5. Execute `submit_installation` when both required outputs are confirmed.

## Cautions
- Installing components with missing prerequisites will void the image. Ensure raster_ready is present before installing Print.
- Do not reinstall components already present in starting_stock (e.g., runtime_ready, layout_ready).
- Avoid unnecessary work unit consumption by installing only Export and Print.
- Submit immediately when both required outputs are ready to prevent voiding the image through redundant actions.

Current observations and environment feedback always override this skill.