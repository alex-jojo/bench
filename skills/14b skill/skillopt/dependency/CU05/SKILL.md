

## Component Prerequisites

- **install_runtime** requires no inputs, produces `runtime_ready`
- **install_glyph** requires `runtime_ready`, produces `glyph_ready`
- **install_font** requires `runtime_ready` and `glyph_ready`, produces `font_ready`
- **install_text** requires `runtime_ready`, `glyph_ready`, and `font_ready`, produces `text_ready`
- **install_layout** requires `runtime_ready`, `glyph_ready`, `font_ready`, and `text_ready`, produces `layout_ready`
- **install_pdf** and **install_export** require `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, and `layout_ready`
- **install_raster**, **install_screen**, and **install_preview** require `text_ready`

**State Transition Rule**: When `required_output` is achieved (e.g., `raster_ready`), the agent must submit via `submit_installation` immediately. Installing any other components afterward will trigger a `missing_processing_prerequisite` failure due to unmet dependencies for those non-target components.

**Submission Rule**: `submit_installation` is valid only when `required_output` (e.g., `pdf_ready`/`export_ready`) is in `available_outputs`

**Ordered Decision Rule**: If `required_output` is present in `available_outputs`, the agent must prioritize `submit_installation` over any other installation tools. This prevents unnecessary installations that may have unmet prerequisites.
