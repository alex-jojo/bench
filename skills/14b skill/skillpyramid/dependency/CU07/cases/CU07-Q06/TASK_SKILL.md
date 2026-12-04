# Export, Preview, and Print Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export, Preview, and Print components on a workstation with minimal calls when font, glyph, and runtime are already present

## Possible Strategies
Install only the three required components (export, preview, print) in a sequence that satisfies their dependencies. Verify prerequisites using inspect before installing each component to avoid voiding the image.

## Retrieved Lessons
- component-installation-sequencing-with-prerequisite-validation: Ensures installations are only performed when prerequisites are met
- dependency-cu07-cu07-r02: Highlights export component's dependency on layout_ready
- dependency-cu07-cu07-r13: Suggests print component requires additional prerequisites beyond runtime, glyph, font

## Execution Checklist
1. Use inspect to verify current available_outputs and remaining resources
2. Confirm starting_stock contains font_ready, glyph_ready, runtime_ready
3. Check if layout_ready is present (required for export_ready)
4. Check if text_ready, screen_ready, and raster_ready are present (required for preview_ready and print_ready)
5. Install missing prerequisites in logical sequence (layout, text, screen, raster)
6. Install export component after layout_ready is available
7. Install preview component after text_ready and screen_ready are available
8. Install print component after raster_ready is available
9. Submit when export_ready, preview_ready, and print_ready are all confirmed in available_outputs

## Cautions
- Avoid installing components already present in starting_stock
- Verify no hidden prerequisites exist between export/preview/print components
- Ensure work_units are sufficient before performing installations
- Do not install components with unmet prerequisites (e.g., export without layout_ready)
- Submit only when all required outputs are confirmed ready

Current observations and environment feedback always override this skill.