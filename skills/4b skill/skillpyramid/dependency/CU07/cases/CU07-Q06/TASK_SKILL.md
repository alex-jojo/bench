# Install Export, Preview, and Print

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export, Preview, and Print components to achieve the required outputs in a sequence that leverages existing starting_stock components.

## Possible Strategies
Install missing components in sequence using available tools, leveraging existing starting_stock components (font_ready, glyph_ready, runtime_ready). Follow the standardized installation workflow from retrieved skills to ensure prerequisites are met.

## Retrieved Lessons
- **dependency-cu07-cu07-r11**: Sequential installation for preview_ready requires components like text, layout, raster, pdf.
- **dependency-cu07-cu07-r13**: Print_ready requires components in the sequence runtime → glyph → font → text → layout → raster → pdf → print.
- **dependency-cu07-cu07-r02**: Standardized workflow for export_ready involves installing runtime → glyph → font → text → layout → raster → pdf.

## Execution Checklist
1. **Inspect** current available_outputs to confirm starting_stock components (font_ready, glyph_ready, runtime_ready) are present.
2. **Install Export** using `install_export` to produce `export_ready`.
3. **Install Text** using `install_text` to produce `text_ready`.
4. **Install Layout** using `install_layout` to produce `layout_ready`.
5. **Install Raster** using `install_raster` to produce `raster_ready`.
6. **Install PDF** using `install_pdf` to produce `pdf_ready`.
7. **Install Preview** using `install_preview` to produce `preview_ready`.
8. **Install Print** using `install_print` to produce `print_ready`.
9. **Submit** using `submit_installation` when all required outputs (`export_ready`, `preview_ready`, `print_ready`) are confirmed as ready.

## Cautions
- Avoid installing components already ready (e.g., font_ready, glyph_ready, runtime_ready) to prevent voiding the image.
- Manage work units carefully; each installation consumes one work unit.
- Verify prerequisites before installation (e.g., text_ready must be installed before preview_ready).
- If any component is missing, resequence installations to meet dependencies.
- Submit only when all required outputs are confirmed ready.