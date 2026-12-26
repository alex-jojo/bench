

**Component Prerequisites**
- `install_export` requires `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, and `layout_ready` to be available in `available_outputs` before execution.
- `install_pdf` requires `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, and `raster_ready` to be available in `available_outputs` before execution.
- `install_print` requires `raster_ready` to be present in `available_outputs` before execution.
- `install_preview` requires `screen_ready` and `raster_ready` to be present in `available_outputs` before execution.
- `install_screen` requires `layout_ready` and `raster_ready` to be present in `available_outputs` before execution.
- `install_raster` requires `runtime_ready` and `glyph_ready` to be present in `available_outputs` before execution.
- `install_font` requires `runtime_ready` and `glyph_ready` to be present in `available_outputs` before execution.
- `install_text` requires `runtime_ready`, `glyph_ready`, and `font_ready` to be present in `available_outputs` before execution.
- `install_layout` requires `runtime_ready`, `glyph_ready`, `font_ready`, and `text_ready` to be present in `available_outputs` before execution.

**Installation Order Constraints**
1. `install_runtime` must be the first action in all workflows
2. `install_glyph` must precede `install_font`, `install_text`, `install_layout`, `install_raster`
3. `install_font` must precede `install_text`, `install_layout`
4. `install_text` must precede `install_layout`
5. `install_layout` must precede `install_screen`
6. `install_raster` must precede `install_print`, `install_preview`, `install_screen`
7. Target components (`pdf`, `export`, `preview`, `print`, `screen`) must be installed after their full prerequisite chains are satisfied

**Resource Management**
- Each installation action consumes 1 work unit and 1 remaining call
- `submit_installation` consumes 0 resources but requires `required_output` to be in `available_outputs`
- Installing with missing prerequisites or installing already-ready components voids the image and ends the order

**State Transitions**
- Successful installation adds [component]_ready to `available_outputs`
- `submit_installation` is valid only when `required_output` is in `available_outputs`
- Attempting to install an already-ready component permanently voids the image
