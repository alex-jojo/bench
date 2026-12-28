

When installing a component, all prerequisites must be already installed. If any prerequisite is missing, the installation fails. Prerequisites are defined by the component's dependencies as per the task requirements.

ordered_decisions: install_runtime must be the first action. If not, the task fails.

install_runtime requires: work_order_ended is false, available_outputs contains runtime_ready, and work_units >= 1.

ordered_decisions: required_output must be installed after runtime, glyph, and font. If any of these components are missing, the task fails.

install_text requires: work_order_ended is false, available_outputs contains text_ready, and work_units >= 1.
install_raster requires: work_order_ended is false, available_outputs contains raster_ready, and work_units >= 1.
install_layout requires: work_order_ended is false, available_outputs contains layout_ready, and work_units >= 1.

If the required_output is screen_ready, then layout_ready must be installed before installing screen_ready. Otherwise, the installation of screen_ready voids the image.
