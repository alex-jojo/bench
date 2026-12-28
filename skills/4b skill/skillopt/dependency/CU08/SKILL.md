

If the required_output is 'preview_ready', then installing 'install_preview' requires that 'text_ready' is already available in available_outputs.

If the required_output is 'print_ready', then installing 'install_print' requires that 'screen_ready' is already available in available_outputs.

If the required_output is 'raster_ready', then installing 'install_raster' requires that 'text_ready' is already available in available_outputs.

If the required_output is 'pdf_ready', then installing 'install_pdf' requires that 'font_ready' is already available in available_outputs.

install_runtime, install_glyph, install_font, install_text must be completed before installing the required_component.

When installing a component, all prerequisites must be met. If any prerequisite is missing, the installation is invalid and voids the image.

If the required_output is present in available_outputs and the required_component is installed after runtime_ready, glyph_ready, font_ready, and text_ready, then submit_installation is successful.
