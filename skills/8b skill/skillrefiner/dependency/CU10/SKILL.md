---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Component upgrade skill

## Rules
- **Starting stock**: runtime_ready is always available initially. Other components (font, glyph, text, layout, raster, pdf, export, screen, preview) must be installed explicitly.
- **Required output installation order**: The target component must be installed last after all its prerequisites. For example:
  - export_ready requires runtime, glyph, font, text, raster, pdf
  - pdf_ready requires raster, text, font, glyph, runtime
  - print_ready requires raster, text, font, glyph, runtime
  - screen_ready/preview_ready require runtime, glyph, font, layout
- **Prerequisite dependencies**:
  - runtime_ready is a prerequisite for glyph, text, layout, export, pdf, print, screen, preview
  - font_ready is required for text_ready and may precede layout_ready
  - layout_ready requires runtime, glyph, font
  - text_ready requires runtime, glyph, font
  - raster_ready is a prerequisite for pdf_ready/print_ready
- **Independent components**: Non-target components (e.g., runtime, glyph, font) can be installed in any order as long as prerequisites for dependent components are met.
- **Submission**: Only submit when all requested outputs are available in available_outputs.

## Success conditions
- All required outputs must be installed in the correct order with prerequisites fulfilled.
- No installation attempts should fail due to missing prerequisites.

## Failure cases
- Installing a component without its prerequisites voids the image.
- Missing critical prerequisites like raster_ready (CU10-R16) or layout_ready (CU10-R12) will cause failures.

## Key observations
- "CU10-R01": Successful submission after installing all seven components (runtime, glyph, font, text, raster, pdf, export) in correct order.
- "CU10-R17": Screen_ready installed after runtime, glyph, font, layout (prerequisites for screen/preview).
- "CU10-R16": Task failed due to missing raster_ready, which is a prerequisite for pdf_ready/print_ready.
- "CU10-R12": Preview installation failed despite having runtime, font, glyph, text but missing layout_ready.
- "CU10-R02": Export installation failed due to missing prerequisites (font, glyph not listed as export's prerequisites in tool descriptions).

