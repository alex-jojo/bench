

## Component Installation Dependencies

**Core Prerequisites**:
- `install_preview` requires `layout_ready` and `raster_ready`
- `install_print` requires `raster_ready` and `screen_ready`
- `install_pdf` requires `layout_ready` and `raster_ready`
- `install_screen` requires `raster_ready`

**Conditional Chains**:
- For `export_ready`: runtime → glyph → font → layout → pdf → export
- For `text_ready`/`layout_ready`: runtime → glyph → font → text → [raster if needed] → target
- For `screen_ready`/`preview_ready`/`print_ready`: runtime → glyph → font → text → raster → target

Attempting installation without prerequisites voids the image.

**Dependency Constraints**:
- Install only components in the required_output's dependency chain
- Installing unrelated components (e.g., `glyph_ready`, `text_ready`) invalidates target installation
- `install_font` is required only for `text_ready` or `layout_ready` targets

**Installation Order Rules**:
1. Always install_runtime first
2. Always install_glyph next
3. install_font only if target is text_ready or layout_ready
4. install_text → install_raster → install_target (for non-export targets)
5. install_pdf → install_export (for export_ready)
6. submit_installation when required_output is available

**Submission Rule**:
- Must submit immediately when required_output is achieved
- Any installations after submission void the image
- Inspect can be used mid-flow without affecting success
