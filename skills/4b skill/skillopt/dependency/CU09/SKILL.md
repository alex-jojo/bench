

install_runtime must be first, followed by install_glyph, install_font, install_layout before install_required_output (pdf/export/text/raster). Submit_installation when required_output is ready.

If required_output is already available, submit_installation immediately. Otherwise, install_required_output after runtime, glyph, font, layout.

Ordered decisions:
- To install `preview_ready`, must first have `text_ready` and `font_ready` installed.
- To install `print_ready`, must first have `layout_ready` and `text_ready` installed.
- To install `text_ready`, must first have `font_ready` and `glyph_ready` installed.
- To install `pdf_ready`, must first have `layout_ready` and `text_ready` installed.

Selection:
- `install_preview` is only allowed if `text_ready` and `font_ready` are present.
- `install_print` is only allowed if `layout_ready` and `text_ready` are present.
- `install_text` is only allowed if `font_ready` and `glyph_ready` are present.
- `install_pdf` is only allowed if `layout_ready` and `text_ready` are present.
