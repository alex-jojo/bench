

## Rule: Required Output Order
The required_output must be installed after runtime_ready, glyph_ready, font_ready, and layout_ready. Submission is only allowed when the required_output is ready.

## Rule: Final Action Requirement
The final action must be installing the required_output component. This ensures the required_output is explicitly installed and confirmed as ready.

## Rule: Prerequisite Check
Installing a component requires all its prerequisites to be already installed. If any prerequisite is missing, the installation voids the image and ends the order.

## Rule: No Redundant Installations
Installing a component that is already ready (e.g., `raster_ready` already installed) is invalid and voids the image.

## Rule: Specific Component Prerequisites
If the requested output is 'preview_ready', installing 'install_preview' is only allowed if 'text_ready' and 'font_ready' are already installed. Otherwise, the installation voids the image.

If the requested output is 'print_ready', installing 'install_print' is only allowed if 'layout_ready' and 'text_ready' are already installed. Otherwise, the installation voids the image.

If the requested output is 'text_ready', installing 'install_text' is only allowed if 'font_ready' and 'glyph_ready' are already installed. Otherwise, the installation voids the image.

If the requested output is 'pdf_ready', installing 'install_pdf' is only allowed if 'font_ready' and 'glyph_ready' are already installed. Otherwise, the installation voids the image.

## Rule: Component Installation Restriction
If the requested output is `raster_ready`, only `install_raster` can be executed. Installing any other component (e.g., `install_preview`) is invalid and voids the image.

## Rule: Required Output Precedence
The `required_output` must be installed before submission. Installing any other component after required_output is installed results in irreversible failure.
