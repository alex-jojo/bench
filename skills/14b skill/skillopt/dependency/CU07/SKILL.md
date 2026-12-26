

**Component Installation Dependencies**

| Tool | Required Prerequisites | Source Support |
|------|-----------------------|----------------|
| `install_export` | `pdf_ready` (Success Group) | 4 |
| `install_pdf` | `layout_ready` + `raster_ready` (Failure Group), `runtime_ready` + `glyph_ready` + `font_ready` + `text_ready` + `layout_ready` + `raster_ready` (Success Group) | 4 |
| `install_preview` | `layout_ready` + `screen_ready` (Failure Group), `runtime_ready` + `glyph_ready` + `font_ready` + `text_ready` + `layout_ready` + `screen_ready` (Success Group) | 4 |
| `install_print` | `layout_ready` + `raster_ready` (Failure Group), `runtime_ready` + `glyph_ready` + `font_ready` + `text_ready` + `layout_ready` + `raster_ready` (Success Group) | 4 |
| `install_screen` | `text_ready` + `layout_ready` (Failure Group), `runtime_ready` + `glyph_ready` + `font_ready` + `text_ready` + `layout_ready` (Success Group) | 4 |
| `install_text` | None (Failure Group), `runtime_ready` + `glyph_ready` + `font_ready` (Success Group) | 4 |
| `install_layout` | `runtime_ready` + `glyph_ready` + `font_ready` + `text_ready` (Success Group) | 4 |
| `install_raster` | `runtime_ready` + `glyph_ready` + `font_ready` + `text_ready` + `layout_ready` (Success Group) | 4 |
| `install_font` | `runtime_ready` + `glyph_ready` (Success Group) | 4 |
| `install_glyph` | `runtime_ready` (Success Group) | 4 |
| `install_runtime` | None (Success Group) | 4 |

**Installation Order Constraints**

Components must be installed in this strict sequence: `install_runtime` → `install_glyph` → `install_font` → `install_text` → `install_layout` → `install_raster` → `install_screen` → `install_preview` → `install_print` → `install_pdf` → `install_export`. Skipping non-required components is allowed if they are not prerequisites for the target output. If `runtime_ready` is present in starting_stock, `install_runtime` may be skipped.

**State Transition Rules**

- `install_runtime` adds `runtime_ready` to available_outputs
- `install_glyph` adds `glyph_ready` when `runtime_ready` exists
- `install_font` adds `font_ready` when `runtime_ready` and `glyph_ready` exist
- `install_text` adds `text_ready` when `runtime_ready`, `glyph_ready`, and `font_ready` exist
- `install_layout` adds `layout_ready` when `runtime_ready`, `glyph_ready`, `font_ready`, and `text_ready` exist
- `install_raster` adds `raster_ready` when `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, and `layout_ready` exist
- `install_screen` adds `screen_ready` when `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, and `layout_ready` exist
- `install_preview` adds `preview_ready` when `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, and `screen_ready` exist
- `install_print` adds `print_ready` when `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, and `raster_ready` exist
- `install_pdf` adds `pdf_ready` when `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, and `raster_ready` exist
- `install_export` adds `export_ready` when `pdf_ready` exists

**Submission Rule**
`submit_installation` is valid only when `required_output` is in `available_outputs`. This was confirmed in all trajectories before final submission.
