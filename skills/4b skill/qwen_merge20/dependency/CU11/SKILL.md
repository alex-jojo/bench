

```markdown
# CU11 Installation Skill

## Application Procedure
1. **Inspect** the current image to determine available outputs and remaining resources.
2. **Install components** in the following order, ensuring all prerequisites are met:
   - `install_runtime`
   - `install_glyph`
   - `install_font`
   - `install_layout`
   - `install_pdf`
   - `install_export`
3. **Submit** the work order only when all required outputs (`export_ready`) are explicitly available in `available_outputs`.

## Conditional Rules
- **Prerequisite Check**: Install a component only if all its prerequisites are already ready. Missing prerequisites void the image and end the order.
- **Single-Use Installation**: Installing a component that is already ready (e.g., `runtime_ready`) voids the image and ends the order.
- **Order Dependency**: 
  - `install_export` requires `layout_ready` and `pdf_ready` (inferred from failure cases).
  - `install_pdf` requires `runtime_ready`, `font_ready`, `glyph_ready`, and `layout_ready` (observed in successful sequences).
  - `install_preview` requires `layout_ready` (confirmed by failure in untested cases).
- **Submission Rule**: Submit only when all requested outputs (e.g., `export_ready`) are explicitly present in `available_outputs`.

## Supported Cases
- **Successful Sequence**: 
  - `install_runtime` → `install_glyph` → `install_font` → `install_layout` → `install_pdf` → `install_export` → `submit_installation`.
- **Failure Conditions**: 
  - Attempting to install `install_export` without `layout_ready` or `pdf_ready` voids the image.
  - Installing a component that is already ready (e.g., `runtime_ready`) voids the image.
  - Installing `install_pdf` without `runtime_ready`, `font_ready`, `glyph_ready`, or `layout_ready` voids the image.

## Unresolved Cases
- **Prerequisite Ambiguity**: The exact dependencies for `install_export` and `install_preview` are not fully specified in the evidence. 
- **Alternative Sequences**: Other installation orders (e.g., `install_pdf` before `install_layout`) may work but are untested.
- **Non-Listed Dependencies**: Some components (e.g., `install_screen`) may depend on unobserved prerequisites, leading to premature termination of the work order.

## Notes
- **Work Unit Management**: Each installation consumes one work unit. Install only missing components to minimize calls.
- **Reordering**: Independent installations (e.g., `install_text` vs. `install_raster`) can be reordered, but dependencies must be respected.
- **Submission Timing**: Submit only when all required outputs are confirmed in `available_outputs`, even if other components are installed.
```