# Print Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component (print_ready) on a workstation where all required dependencies are already present in the starting_stock.

## Possible Strategies
Verify existing components meet Print dependencies through inspection, install Print directly since no prerequisites are missing, then submit the completed image.

## Retrieved Lessons
- **dependency-cu04-cu04-r14**: Print installation requires prerequisite validation, but this case confirms dependencies (pdf_ready, raster_ready) are already satisfied
- **dependency-chain-installation-process**: Framework for validating prerequisites through sequential installation, though not needed here due to pre-existing dependencies

## Execution Checklist
1. Use `inspect` to confirm available_outputs contains: font_ready, glyph_ready, layout_ready, pdf_ready, raster_ready, runtime_ready, text_ready
2. Verify no missing prerequisites for print_ready (based on starting_stock and tool definitions)
3. Execute `install_print` to produce print_ready
4. Confirm print_ready appears in available_outputs
5. Execute `submit_installation` when all required outputs are ready

## Cautions
- Ensure no hidden dependencies exist beyond already-installed components (e.g., export_ready or screen_ready might be untested prerequisites)
- Avoid redundant installations that would void the image (e.g., re-installing already-ready components)
- Submit only when print_ready is explicitly confirmed in available_outputs

Current observations and environment feedback always override this skill.