---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Component upgrade skill

## Rules
- install_export requires layout_ready, pdf_ready, and print_ready to be installed
- install_layout requires install_runtime, install_glyph, install_font, and install_text in sequence
- install_preview requires install_screen to be completed before installation
- install_print requires install_raster to be installed after install_glyph
- install_screen requires install_text to be completed
- install_text requires font_ready and glyph_ready as prerequisites
- install_font requires runtime_ready and glyph_ready
- install_raster requires runtime_ready and glyph_ready
- install_runtime is a prerequisite for glyph_ready, font_ready, raster_ready, text_ready, layout_ready, screen_ready, and print_ready
- install_glyph is a prerequisite for font_ready, raster_ready, text_ready, layout_ready, screen_ready, and print_ready
- install_font is a prerequisite for text_ready, layout_ready, screen_ready, and print_ready
- install_text is a prerequisite for layout_ready and screen_ready
- install_layout is a prerequisite for preview_ready
- install_screen is a prerequisite for preview_ready
- install_preview is a prerequisite for submission when preview_ready is required
- install_export is only valid when layout_ready, pdf_ready, and print_ready are all installed

## Acceptance Requirements
- export_ready: layout_ready, pdf_ready, and print_ready must be installed
- font_ready: runtime_ready and glyph_ready must be installed
- raster_ready: runtime_ready and glyph_ready must be installed
- text_ready: font_ready and glyph_ready must be installed
- layout_ready: runtime_ready → glyph_ready → font_ready → text_ready sequence
- preview_ready: screen_ready must be installed
- print_ready: raster_ready must be installed after glyph_ready
- screen_ready: text_ready must be installed

## Terminal Acceptance
- Submit when all requested outputs are ready, including dependencies for required_output
- Invalid actions (e.g., missing prerequisites) void the candidate and end the work order

## Key Observations
- CU01/R02: export_ready failed due to missing layout_ready and pdf_ready
- CU01/R14: export_ready failed due to missing print_ready
- CU01/R05: glyph_ready was installed without runtime_ready when it was the required_output
- CU01/R19: text_ready was achieved after font_ready and glyph_ready
- CU01/R07: layout_ready requires runtime → glyph → font → text sequence
- CU01/R11: preview_ready depends on screen_ready, which requires text_ready
- CU01/R13: print_ready requires raster_ready after glyph_ready
- CU01/R17: screen_ready depends on text_ready

## Confirmed Dependencies
- runtime_ready is a prerequisite for glyph_ready, font_ready, raster_ready, text_ready, layout_ready, screen_ready, and print_ready
- glyph_ready is a prerequisite for font_ready, raster_ready, text_ready, layout_ready, screen_ready, and print_ready
- font_ready is a prerequisite for text_ready, layout_ready, screen_ready, and print_ready
- text_ready is a prerequisite for layout_ready and screen_ready
- layout_ready is a prerequisite for preview_ready
- screen_ready is a prerequisite for preview_ready