# Export-Preview-Print Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export, Preview, and Print components on a workstation where Runtime, Font, and Glyph are already present but Text is missing. Ensure all required outputs (export_ready, preview_ready, print_ready) are ready before submission.

## Possible Strategies
Install missing dependencies in sequence: first complete the base dependency chain (Runtime → Glyph → Font → Text), then install layout and PDF for Export, raster and screen for Preview, and finally install Export, Preview, and Print components.

## Retrieved Lessons
- **runtime-glyph-font-text-chain**: Ensures the foundational dependencies (Runtime, Glyph, Font, Text) are installed first. Reuse this if Text is missing.
- **dependency-cu05-cu05-r14**: Print requires the base chain but no additional dependencies beyond Text.
- **dependency-cu05-cu05-r11**: Preview requires Raster and Screen components after the base chain.
- **dependency-cu05-cu05-r01**: Export requires Layout and PDF components after the base chain.

## Execution Checklist
1. **Install Text** (if not already present in `starting_stock`):
   - Use `install_text` to produce `text_ready`. This completes the base dependency chain (Runtime → Glyph → Font → Text).
   - Verify `text_ready` is present in `available_outputs` without voiding the image.

2. **Install Layout and PDF** (for Export):
   - Install `install_layout` to produce `layout_ready`.
   - Install `install_pdf` to produce `pdf_ready`.
   - Ensure both are present in `available_outputs`.

3. **Install Raster and Screen** (for Preview):
   - Install `install_raster` to produce `raster_ready`.
   - Install `install_screen` to produce `screen_ready`.
   - Ensure both are present in `available_outputs`.

4. **Install Required Components**:
   - Install `install_export` to produce `export_ready`.
   - Install `install_preview` to produce `preview_ready`.
   - Install `install_print` to produce `print_ready`.
   - Verify all three are present in `available_outputs`.

5. **Submit**:
   - Use `submit_installation` when `export_ready`, `preview_ready`, and `print_ready` are all confirmed.

## Cautions
- **Dependency Order**: Installing components out of order (e.g., Export before Layout or PDF) will void the image.
- **Redundant Installs**: Do not reinstall components already marked as `ready` in `starting_stock` (e.g., Font, Glyph, Runtime).
- **Work Units**: Each installation consumes 1 work unit. Ensure sufficient `work_units` are available before proceeding.
- **Single-Use Installation**: Installing a component with unmet prerequisites (e.g., Preview without Raster/Screen) permanently voids the image.

Current observations and environment feedback always override this skill.