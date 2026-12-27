

```markdown
# CU07 Skill: Component Installation and Submission

## Application Procedure
1. **Inspect** the current image to determine available outputs and missing components.
2. **Install components** in the sequence required to satisfy the `required_output`:
   - **`export_ready`**: Install `install_glyph`, `install_font`, `install_text`, `install_layout`, `install_raster`, `install_pdf`, then `install_export`.
   - **`font_ready`**: Install `install_font` (no prerequisites required).
   - **`text_ready`**: Install `install_text` (no prerequisites required).
   - **`layout_ready`**: Install `install_layout` after `install_runtime`, `install_glyph`, `install_font`, `install_text`.
   - **`pdf_ready`**: Install `install_pdf` after `install_layout`.
   - **`preview_ready`**: Install `install_preview` after `install_runtime`, `install_glyph`, `install_font`, `install_text`, `install_layout`, `install_screen`.
   - **`print_ready`**: Install `install_print` (no prerequisites required).
   - **`screen_ready`**: Install `install_screen` after `install_runtime`, `install_glyph`, `install_font`, `install_text`, `install_layout`.
   - **`raster_ready`**: Install `install_raster` after `install_runtime`, `install_glyph`, `install_font`, `install_layout`.
3. **Submit** when all requested outputs (including the `required_output`) are ready.

## Conditional Rules
- **Install only missing components** needed for the `required_output`. Do not install redundant or unrelated components.
- **Single-use installation**: Installing a component already ready or with missing prerequisites voids the image and ends the order.
- **Dependency Check**: 
  - `export_ready` requires all components before it in the sequence (`glyph`, `font`, `text`, `layout`, `raster`, `pdf`).
  - `layout_ready` requires `runtime`, `glyph`, `font`, `text`.
  - `pdf_ready` requires `layout_ready`.
  - `preview_ready` requires `runtime`, `glyph`, `font`, `text`, `layout`, `screen`.
  - `screen_ready` requires `runtime`, `glyph`, `font`, `text`, `layout`.
  - `raster_ready` requires `runtime`, `glyph`, `font`, `layout`.
- **Reuse pre-supplied components**: Use `glyph_ready`, `runtime_ready`, and other pre-supplied outputs where applicable.
- **Submit only when all outputs are ready**: Submit after the `required_output` and any other requested outputs are confirmed in `available_outputs`.

## Unresolved Cases
- **`export_ready`**: The trajectory confirms it requires all preceding components, but untested whether it could be achieved without them (e.g., skipping `install_layout`).
- **`preview_ready`**: The failure in the trajectory suggests a missing prerequisite (e.g., `layout_ready` or `screen_ready`), but the exact dependency is unconfirmed.
- **`print_ready`**: The trajectory shows it failed due to a missing prerequisite, but the specific component required is not identified.
- **`screen_ready`**: The required output depends on `runtime`, `glyph`, `font`, `text`, and `layout`, but the exact dependency chain is not fully specified.
- **`raster_ready`**: The required output depends on `runtime`, `glyph`, `font`, and `layout`, but the trajectory does not confirm if `layout` is strictly required.

## Notes
- **Installation Order Flexibility**: While the trajectory enforces a specific sequence for some outputs (e.g., `export_ready`), the rules allow independent reordering of installations as long as dependencies are met.
- **Work Unit Constraints**: If work units are exhausted, installation has no effect. Ensure submissions are made before work units are depleted.
- **Invalid Actions**: If an installation fails (e.g., due to missing prerequisites), the image is voided, and the task ends immediately.

## Example Workflow
1. **Inspect**: Confirm `glyph_ready`, `runtime_ready` are pre-supplied.
2. **Install**: `install_font`, `install_text`, `install_layout`, `install_raster`, `install_pdf`, `install_export`.
3. **Submit**: When `export_ready` is confirmed in `available_outputs`.

This skill ensures minimal calls by following observed dependencies and reusing pre-supplied components, while adhering to the rules of single-use installations and submission requirements.
```