# Export and Print Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Print components on a workstation with preloaded dependencies (font, glyph, layout, raster, runtime, text) to achieve required outputs: export_ready AND print_ready.

## Possible Strategies
Install missing components in sequence, leveraging preloaded dependencies, then submit when both outputs are ready. Verify prerequisites for Export (PDF) and Print (raster) before installation.

## Retrieved Lessons
- **dependency-cu02-cu02-r14**: Print installation may require prerequisite checks, but raster is already present in starting_stock.
- **dependency-cu02-cu02-r01**: Export installation requires PDF as a prerequisite, even though it's not a required output.

## Execution Checklist
1. **Inspect** available_outputs to confirm export_ready and print_ready are not already present.
2. **Install PDF** (if not already present) to satisfy Export's prerequisite.
3. **Install Export** to produce export_ready.
4. **Install Print** to produce print_ready (raster is already in starting_stock).
5. **Submit** when both export_ready and print_ready are present in available_outputs.

## Cautions
- Verify no hidden prerequisites exist for Export/Print (e.g., PDF for Export).
- Installing components with missing dependencies voids the image.
- Work units and calls are limited resources; prioritize necessary installations.
- Do not reinstall already-ready components (e.g., raster_ready) to avoid voiding the image.

Current observations and environment feedback always override this skill.