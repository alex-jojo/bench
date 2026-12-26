

## Component Installation Dependencies

**Prerequisite Rules:**
- `install_runtime`: no prerequisites
- `install_glyph`: requires `runtime_ready`
- `install_font`: requires `runtime_ready` and `glyph_ready`
- `install_text`: requires `runtime_ready`, `glyph_ready`, and `font_ready`
- `install_layout`: requires `runtime_ready`, `glyph_ready`, and `font_ready`
- `install_screen`: requires `runtime_ready`, `glyph_ready`, `font_ready`, and `text_ready`
- `install_pdf`: requires `runtime_ready`, `glyph_ready`, `font_ready`, and `layout_ready`
- `install_raster`: requires `runtime_ready`, `glyph_ready`, `font_ready`, `layout_ready`, and `pdf_ready`
- `install_preview`: requires `screen_ready`
- `install_export`: requires `pdf_ready`
- `install_print`: requires `runtime_ready`, `glyph_ready`, `font_ready`, `layout_ready`, `pdf_ready`, and `raster_ready`

**Execution Constraints:**
1. Only install components explicitly listed in the task's `required_output` dependency chain
2. Install components in order: runtime → glyph → font/text → layout/screen → pdf → raster → preview/export/print
3. Installing components not in the required_output chain voids the work image
4. Verify prerequisites using `inspect` before installation when uncertain

**Failure Prevention Rules:**
- Installing components not in the required_output dependency chain creates missing_prerequisite errors for required components (e.g., installing Text before PDF caused PDF to fail despite Font being ready)
- The required_output must be installed last, after all its prerequisites are met
- Installing unrelated components first creates irreversible conflicts (e.g., installing Font before Export caused Export to fail despite runtime_ready being present)

**State Transitions:**
- Each `install_*` action adds the corresponding `*_ready` to `available_outputs`
- `submit_installation` is valid only when `required_output` is in `available_outputs`
- Installing a component that is already ready or installing with missing prerequisites voids the work image

**Work Unit Costs:**
- Each `install_*` tool consumes 1 work unit
- `submit_installation` consumes 0 work units
- Installation attempts with no work units left have no effect
