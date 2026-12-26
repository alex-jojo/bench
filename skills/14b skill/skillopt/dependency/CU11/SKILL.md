

**Component Dependencies**
| Tool | Prerequisites | Output |
|------|----------------|--------|
| install_runtime | None | runtime_ready |
| install_glyph | runtime_ready | glyph_ready |
| install_font | runtime_ready, glyph_ready | font_ready |
| install_layout | font_ready, glyph_ready, runtime_ready | layout_ready |
| install_pdf | font_ready, glyph_ready, layout_ready, runtime_ready | pdf_ready |
| install_export | font_ready, glyph_ready, layout_ready, pdf_ready, runtime_ready | export_ready |
| install_screen | layout_ready, pdf_ready | screen_ready |
| install_preview | screen_ready | preview_ready |
| install_text | font_ready, glyph_ready, runtime_ready | text_ready |
| install_raster | font_ready, glyph_ready, runtime_ready, text_ready | raster_ready |
| install_print | raster_ready, text_ready | print_ready |

**Conflicting Evidence Notes**
- `install_preview` also requires `layout_ready` and `raster_ready` (failure evidence)
- `install_export` may require only `layout_ready` (failure evidence)
- `install_pdf` may require only `font_ready` and `text_ready` (failure evidence)

**Installation Constraints**
- Only install components explicitly required for `required_output`.
- Installing unrelated components may violate prerequisites (e.g., `glyph` for `export_ready` without `layout_ready`).
- Verify all prerequisites are in `available_outputs` before installing to avoid `missing_processing_prerequisite`.
- Submit immediately when `required_output` is achieved using `submit_installation`.
- `install_runtime` must be installed first (universal prerequisite).
- Install components in dependency-ordered sequence (e.g., `runtime` → `glyph` → `font` → `layout` → `pdf` → `export`).
- Each installation consumes 1 work unit; submission consumes 0.
- Installing with unmet prerequisites voids the image and ends the order.
