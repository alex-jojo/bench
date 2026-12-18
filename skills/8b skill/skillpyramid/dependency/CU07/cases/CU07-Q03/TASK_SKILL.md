# Print Ready Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component (`print_ready`) by sequentially installing required dependencies and validating prerequisites, then submit the completed workstation.

## Possible Strategies
1. Verify starting_stock contains `glyph_ready` and `runtime_ready` (already confirmed).
2. Install missing components in the sequence: `font`, `text`, `layout`, `raster`, `pdf`, `export` to achieve `export_ready`.
3. Install `print` to produce `print_ready`.
4. Submit the completed workstation.

## Retrieved Lessons
- **dependency-cu07-cu07-r13**: Use sequential prerequisite installation workflow (runtime → glyph → font → text → layout → raster → pdf → export → print) to ensure Print readiness.
- **dependency-cu07-cu07-r05**: Validate `glyph_ready` as foundational prerequisite and trigger the shared sequence.
- **dependency-cu07-cu07-r14**: Ensure `export_ready` is achieved before installing `print_ready`.

## Execution Checklist
1. **Check Available Outputs**: Confirm `glyph_ready` and `runtime_ready` are present in `available_outputs`.
2. **Install Font**: Execute `install_font` to produce `font_ready` (costs 1 work unit).
3. **Install Text**: Execute `install_text` to produce `text_ready` (costs 1 work unit).
4. **Install Layout**: Execute `install_layout` to produce `layout_ready` (costs 1 work unit).
5. **Install Raster**: Execute `install_raster` to produce `raster_ready` (costs 1 work unit).
6. **Install PDF**: Execute `install_pdf` to produce `pdf_ready` (costs 1 work unit).
7. **Install Export**: Execute `install_export` to produce `export_ready` (costs 1 work unit).
8. **Install Print**: Execute `install_print` to produce `print_ready` (costs 1 work unit).
9. **Submit Installation**: Execute `submit_installation` to finalize the order (costs 0 work units).

## Cautions
- **Prerequisite Validation**: Ensure `glyph_ready` and `runtime_ready` are present before starting the sequence. Missing prerequisites void the image.
- **Work Unit Limits**: Total installation steps (6 components + 1 print + 1 submit) cost 8 work units, leaving 3 units remaining (within the 11 available).
- **No Redundant Installs**: Avoid reinstalling `glyph_ready` or `runtime_ready` already in starting_stock.
- **Order Sensitivity**: Skipping or reordering components (e.g., installing `print` before `export`) voids the image and ends the order.
- **Submission Timing**: Submit only when `print_ready` is confirmed in `available_outputs`.

Current observations and environment feedback always override this skill.