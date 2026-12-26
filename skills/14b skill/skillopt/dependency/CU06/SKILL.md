

**Installation Constraints**
- All prerequisites for an installation must be present in `available_outputs`; otherwise, the image is voided.
- The first action must be the earliest possible installation in the dependency chain (e.g., `install_runtime` first, then `install_glyph`, etc.), not necessarily the required_output itself.
- Only the installation tool producing the required_output may be used after all its prerequisites are satisfied.

**Core Installation Dependencies**
- `install_runtime`: No prerequisites. Must be executed first.
- `install_glyph`: Requires `runtime_ready`.
- `install_font`: Requires `runtime_ready` and `glyph_ready`.
- `install_text`: Requires `runtime_ready`, `glyph_ready`, and `font_ready`.
- `install_layout`: Requires `runtime_ready`, `glyph_ready`, `font_ready`, and `text_ready`.
- `install_raster`: Requires `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, and `layout_ready`.
- `install_screen`: Requires `runtime_ready`, `glyph_ready`, and `font_ready`.
- `install_preview`: Requires `screen_ready` (from `install_screen`).
- `install_print`: Requires `runtime_ready`, `text_ready`, `layout_ready`, and `raster_ready`.
- `install_pdf`: Requires `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, and `layout_ready`.
- `install_export`: Requires `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, and `pdf_ready`.

**Resource Usage**
- Each installation tool (`install_...`) consumes exactly 1 work unit and 1 call.
- `submit_installation` and `inspect` consume 0 work units but count as 1 call each.

**Submission Rule**
- `submit_installation` must be called only when `required_output` is explicitly present in `available_outputs`. This ends the work order and consumes no work units.
