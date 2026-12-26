# Export and Print Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Print components on a workstation with preloaded dependencies (font, glyph, layout, pdf, raster, runtime, text) using minimal calls.

## Possible Strategies
1. Verify current available outputs to confirm missing components
2. Install Export component if not already ready
3. Install Print component if not already ready
4. Submit when both required outputs are ready

## Retrieved Lessons
- **Component Installation Dependency Management**: Ensures valid installation order and reuse of existing outputs by prioritizing dependencies first (runtime → glyph → font → text → layout → pdf → export/print)
- **Print Installation Dependency Chain**: Confirms that Print requires glyph, font, text, layout, pdf, and raster to be installed first
- **Glyph Installation Independence**: Confirms glyph can be installed directly if runtime is already present

## Execution Checklist
1. **Inspect** available_outputs to confirm export_ready and print_ready are not already present
2. **Install Export** using `install_export` if missing (requires layout_ready which is already in starting_stock)
3. **Install Print** using `install_print` if missing (requires glyph_ready, font_ready, text_ready, layout_ready, pdf_ready, raster_ready which are all in starting_stock)
4. **Submit** via `submit_installation` when both export_ready and print_ready are confirmed in available_outputs

## Cautions
- Installing components with unmet prerequisites will void the image (e.g., if export requires additional unlisted dependencies beyond layout_ready)
- Each installation consumes one work unit (11 available) and one call (13 remaining)
- Avoid installing components that are already ready in starting_stock
- If install_export or install_print fail due to missing prerequisites, the image is voided and the order ends

Current observations and environment feedback always override this skill.