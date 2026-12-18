# Install Export and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Print components on a workstation, ensuring both `export_ready` and `print_ready` are available for use.

## Possible Strategies
Install required components in sequence, verify dependencies from starting_stock, and submit when both outputs are ready.

## Retrieved Lessons
- **sequential-component-installation**: Installs foundational components (runtime, glyph, font, text, layout, raster, pdf) required for higher-level outputs.
- **dependency-cu08-cu08-r02**: Export requires foundational components already present in starting_stock.
- **dependency-cu08-cu08-r13**: Print requires shared core dependencies including `pdf_ready`.

## Execution Checklist
1. **Verify Starting Stock**: Confirm `font_ready`, `glyph_ready`, `layout_ready`, `raster_ready`, `runtime_ready`, `text_ready` are present (already provided).
2. **Install PDF**: Install `pdf_ready` using `install_pdf` (required for print).
3. **Install Export**: Install `export_ready` using `install_export`.
4. **Install Print**: Install `print_ready` using `install_print`.
5. **Submit Installation**: Use `submit_installation` when both `export_ready` and `print_ready` are confirmed in `available_outputs`.

## Cautions
- **No Duplicate Installations**: Avoid reinstalling already-ready components (e.g., `font_ready`).
- **Prerequisite Checks**: Ensure `pdf_ready` is installed before `print_ready`.
- **Resource Limits**: Monitor `work_units` (11 available) and `remaining_calls` (13) to avoid exceeding limits.
- **Order Sensitivity**: Skipping steps (e.g., `pdf_ready`) voids the image. Install in sequence: `pdf_ready` → `export_ready` → `print_ready`.

Current observations and environment feedback always override this skill.