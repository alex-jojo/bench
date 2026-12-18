# Install Export, Preview, and Print Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export, Preview, and Print components to meet the workstation delivery requirements, leveraging pre-existing foundational components from starting_stock.

## Possible Strategies
Install required components in parallel after verifying foundational dependencies from starting_stock. Use the shared core dependency sequence to ensure prerequisites are met for export, preview, and print installations.

## Retrieved Lessons
- **sequential-component-installation**: Ensure all core components (runtime, glyph, font, text, layout, raster, pdf) are installed before higher-level components.
- **dependency-cu08-cu08-r02**: Install export after confirming layout and pdf readiness.
- **dependency-cu08-cu08-r13**: Install print after core components are in place.
- **dependency-cu08-cu08-r09**: Verify all prerequisites before submission to avoid irreversible failure.

## Execution Checklist
1. **Verify Starting Stock**: Confirm `font_ready`, `glyph_ready`, and `runtime_ready` are available via `inspect`.
2. **Install Missing Core Components**: 
   - Use `install_text`, `install_layout`, `install_raster`, and `install_pdf` to complete the core dependency chain.
3. **Install Export**: 
   - Use `install_export` after confirming `layout_ready` and `pdf_ready` via `inspect`.
4. **Install Preview**: 
   - Use `install_preview` after all core components are confirmed via `inspect`.
5. **Install Print**: 
   - Use `install_print` after all core components are confirmed via `inspect`.
6. **Submit Installation**: 
   - Use `submit_installation` only when `export_ready`, `preview_ready`, and `print_ready` are confirmed in `available_outputs`.

## Cautions
- **Work Unit Limits**: 11 work units are available for 3 installs; ensure no exhaustion.
- **Prerequisite Conflicts**: No overlapping installation attempts; install missing core components first.
- **Irreversible Failure**: Missing prerequisites at any step voids the image. Always verify `available_outputs` before proceeding.
- **Order Sensitivity**: Strict dependency order is enforced; skipping steps causes failure.

Current observations and environment feedback always override this skill.