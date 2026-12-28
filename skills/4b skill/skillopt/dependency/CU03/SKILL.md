

Dependencies: install_runtime requires no prerequisites. install_glyph requires runtime_ready. install_font requires glyph_ready and runtime_ready. install_text requires font_ready, glyph_ready, raster_ready, runtime_ready. install_layout requires font_ready, glyph_ready, raster_ready, runtime_ready. install_pdf requires text_ready, layout_ready, font_ready, glyph_ready, runtime_ready. install_export requires text_ready, layout_ready, font_ready, glyph_ready, runtime_ready, pdf_ready. submit_installation requires all required_output in available_outputs.

If required_output is pdf_ready, then install_runtime, install_glyph, install_font, install_text, install_layout must be completed before install_pdf. If required_output is export_ready, then install_runtime, install_glyph, install_font, install_text, install_layout, install_pdf must be completed before install_export.

If installing a component with missing prerequisites (components not in available_outputs), the installation voids the image. Installing a non-required component results in irreversible failure.

Install only components not already ready and with all prerequisites met. Attempting to install a component with missing prerequisites results in irreversible failure.
