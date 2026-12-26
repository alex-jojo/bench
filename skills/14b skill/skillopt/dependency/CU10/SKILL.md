

**Dependency Rule**: To install a component X, it must be the required_output or a prerequisite for the required_output. Installing any other component results in a 'missing_processing_prerequisite' failure.

**Installation Order Rule**: Only the required_output component should be installed. Installing auxiliary components (e.g., glyph, font, text) before the required_output voids the image due to unmet prerequisites.

## Component Prerequisites

- **install_screen** requires `layout_ready`, `font_ready`, `runtime_ready`, `glyph_ready`
- **install_pdf** requires `raster_ready` and `text_ready`
- **install_preview** requires `runtime_ready`, `glyph_ready`, `font_ready`, `layout_ready`, `screen_ready`, and (`export_ready` or `raster_ready`) with `text_ready`
- **install_export** requires `pdf_ready`
- **install_print** requires `layout_ready`, `text_ready`, `runtime_ready`, `glyph_ready`, `font_ready`, `raster_ready`
- **install_layout** requires `runtime_ready`, `glyph_ready`, `font_ready`
- **install_raster** requires `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`
- **install_text** requires `runtime_ready`, `glyph_ready`, `font_ready`
- **install_font** requires `runtime_ready`
- **install_glyph** requires `runtime_ready`
- **install_runtime** requires no prerequisites

State Transitions:
- Installing a component adds its produced output to available_outputs.
- Submitting occurs only when required_output is in available_outputs, ending the work order.
