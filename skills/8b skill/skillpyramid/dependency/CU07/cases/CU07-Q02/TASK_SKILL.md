# Export Installation with Sequential Prerequisite Validation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export component (`export_ready`) by completing the required prerequisite sequence and submitting the work order when all dependencies are satisfied.

## Possible Strategies
1. Verify starting_stock contains `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready`.
2. Install missing components in the sequence: `layout`, `raster`, `pdf`, then `export`.
3. Submit the installation when `export_ready` is achieved.

## Retrieved Lessons
- **dependency-cu07-cu07-r02**: Requires prerequisite sequence (glyph → font → text → layout → raster → pdf) before `install_export`.
- **dependency-cu07-cu07-r04**: Validates `font_ready` as part of the sequence, ensuring no skipped steps.
- **dependency-cu07-cu07-r19**: Ensures `runtime_ready` is installed first, then sequential prerequisites for `text_ready`.

## Execution Checklist
1. **Check Prerequisites**: Confirm `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready` are present in starting_stock.
2. **Install Layout**: Execute `install_layout` if `layout_ready` is not already available.
3. **Install Raster**: Execute `install_raster` if `raster_ready` is not already available.
4. **Install PDF**: Execute `install_pdf` if `pdf_ready` is not already available.
5. **Install Export**: Execute `install_export` to produce `export_ready`.
6. **Submit Installation**: Call `submit_installation` when `export_ready` is confirmed in available_outputs.

## Cautions
- Do not install components already present in starting_stock (e.g., `font_ready`, `glyph_ready`, `text_ready`) to avoid voiding the image.
- Ensure sufficient work_units (11 available) for all installation steps.
- Submit only when `export_ready` is explicitly available in available_outputs.
- Reordering or skipping steps in the prerequisite sequence voids the image and ends the order.