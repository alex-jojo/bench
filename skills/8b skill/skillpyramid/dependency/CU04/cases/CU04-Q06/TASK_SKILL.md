# Install Export, Preview, and Print Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Installs Export, Preview, and Print components when font, glyph, and runtime are already available, ensuring all required outputs are ready for submission.

## Possible Strategies
1. Verify font_ready, glyph_ready, and runtime_ready are available from starting_stock
2. Install screen_ready and raster_ready as prerequisites for Preview and Print
3. Install export_ready, preview_ready, and print_ready components
4. Confirm all required outputs are ready before submission

## Retrieved Lessons
- **Runtime/Glyph Foundation**: Use install-runtime-glyph to ensure runtime and glyph are installed (already available in starting_stock)
- **Preview Dependency**: Preview requires screen_ready (from dependency-cu04-cu04-r11)
- **Print Dependency**: Print requires raster_ready (from dependency-cu04-cu04-r14)
- **Work Unit Management**: Monitor remaining work units (11 available)

## Execution Checklist
1. **Check Prerequisites**: Confirm font_ready, glyph_ready, and runtime_ready are available in starting_stock
2. **Install Screen**: Use install_screen to create screen_ready (required for preview)
3. **Install Raster**: Use install_raster to create raster_ready (required for print)
4. **Install Export**: Use install_export to create export_ready
5. **Install Preview**: Use install_preview to create preview_ready
6. **Install Print**: Use install_print to create print_ready
7. **Verify Completion**: Confirm export_ready, preview_ready, and print_ready are in available_outputs
8. **Submit**: Use submit_installation to finalize the work order

## Cautions
- **Prerequisite Order**: Installing Preview/Print without screen/raster will void the image
- **Work Unit Limits**: 11 work units available - 5 installations (screen, raster, export, preview, print) will leave 6 units remaining
- **No Duplicates**: Installing already-ready components will end the order
- **Submission Only When Ready**: Submit only when all three required outputs (export, preview, print) are confirmed available