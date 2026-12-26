name: component-upgrade
description: Complete work orders by installing components in dependency-respecting order, ensuring required_output is last installed before submission.

rules:
1. Install runtime_ready first (no prerequisites)
2. Install glyph_ready after runtime_ready
3. Install font_ready after runtime_ready and glyph_ready
4. Install text_ready after runtime_ready, glyph_ready, and font_ready
5. Install layout_ready after runtime_ready (no direct dependencies)
6. Install pdf_ready after runtime_ready, glyph_ready, font_ready, and layout_ready
7. Install export_ready last after runtime_ready, glyph_ready, font_ready, layout_ready, and pdf_ready
8. Install preview_ready last after runtime_ready and export_ready
9. Install print_ready last after runtime_ready, glyph_ready, font_ready, text_ready, and raster_ready
10. Install raster_ready after runtime_ready, glyph_ready, font_ready, and text_ready
11. Install screen_ready last after runtime_ready, glyph_ready, font_ready, text_ready, and layout_ready

actions:
- Use inspect to verify available_outputs before each installation
- Install components in sequence defined by rules
- Submit_installation only when required_output is last installed

prerequisites:
- All components must be installed before required_output
- No component may be installed if its prerequisites are unmet

required_output:
- Must be the final installed component
- Must be present in available_outputs before submission