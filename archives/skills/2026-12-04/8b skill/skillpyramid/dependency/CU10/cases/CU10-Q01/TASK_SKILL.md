# Install Export and Preview Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Preview components to meet the target output requirements while managing prerequisites and resource constraints.

## Possible Strategies
1. **Verify Starting Stock**: Confirm the presence of `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready` from the starting stock.
2. **Install Prerequisites**: Install missing components required for `export_ready` and `preview_ready` based on dependency chains.
3. **Install Target Components**: Install `export` and `preview` after ensuring all prerequisites are met.
4. **Submit Installation**: Finalize the work order once both required outputs are available.

## Retrieved Lessons
- **Export Dependency Chain**: Install `raster_ready` and `pdf_ready` before `export_ready` (from `dependency-cu10-cu10-r01`).
- **Preview Sequential Installation**: Install `layout_ready` and `screen_ready` before `preview_ready` (from `dependency-cu10-cu10-r11`).
- **Prerequisite Validation**: Ensure all prerequisites are installed before attempting to install target components (from `dependency-cu10-cu10-r20`).

## Execution Checklist
1. **Check Starting Stock**: Confirm `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready` are available via `inspect`.
2. **Install Raster**: Use `install_raster` to produce `raster_ready` if not already present.
3. **Install PDF**: Use `install_pdf` to produce `pdf_ready` if not already present.
4. **Install Layout**: Use `install_layout` to produce `layout_ready` if not already present.
5. **Install Screen**: Use `install_screen` to produce `screen_ready` if not already present.
6. **Install Export**: Use `install_export` to produce `export_ready` after prerequisites are met.
7. **Install Preview**: Use `install_preview` to produce `preview_ready` after prerequisites are met.
8. **Submit Installation**: Use `submit_installation` when both `export_ready` and `preview_ready` are in `available_outputs`.

## Cautions
- **Resource Limits**: Ensure sufficient work units (11 available) to complete installations without exceeding limits.
- **Prerequisite Checks**: Avoid installing components with missing prerequisites to prevent image voiding.
- **Order Sensitivity**: Follow dependency chains to avoid irreversible failures; reordering may invalidate the workflow.
- **Submission Timing**: Submit only when both `export_ready` and `preview_ready` are confirmed in `available_outputs`.

Current observations and environment feedback always override this skill.