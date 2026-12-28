# Install Preview and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components to achieve `preview_ready` and `print_ready` using existing prerequisites from the starting stock.

## Possible Strategies
1. Confirm Preview and Print are not already ready.
2. Install Preview after verifying prerequisites (Runtime, Glyph, Font, Layout, Screen) are present.
3. Install Print after verifying prerequisites (Runtime, Glyph, Font, Text, Raster) are present.
4. Submit once both components are ready.

## Retrieved Lessons
- **dependency-cu10-cu10-r11**: Ensure Preview is installed after all required prerequisites (Runtime, Glyph, Font, Layout, Screen) are present.
- **dependency-cu10-cu10-r13**: Use a sequential installation pattern to install Print after all required components are available.

## Execution Checklist
1. [inspect] Verify that `preview_ready` and `print_ready` are not present in available_outputs.
2. [install_preview] Install Preview component (prerequisites: runtime_ready, glyph_ready, font_ready, layout_ready, screen_ready are already present).
3. [install_print] Install Print component (prerequisites: runtime_ready, glyph_ready, font_ready, text_ready, raster_ready are already present).
4. [submit_installation] Submit the work image when both `preview_ready` and `print_ready` are confirmed.

## Cautions
- Do not install components that are already ready (`preview_ready` or `print_ready`).
- Verify all prerequisites are present before installation to avoid voiding the image.
- Submit only when both target outputs are explicitly ready.
- If any prerequisite is missing, the installation voids the image and ends the order.