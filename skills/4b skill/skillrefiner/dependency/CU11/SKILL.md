---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Component upgrade skill

## Rules
- install_glyph requires install_runtime to be completed prior to installation (CU11/R05)
- install_export requires layout_ready or pdf_ready to be installed first (CU11/R02/R08)
- install_preview requires layout_ready to be present (CU11/R12)
- install_print requires text_ready and raster_ready to be installed after font_ready (CU11/R13/R19)
- install_screen is not required for required_output (CU11/R18/R20)
- install_text must follow font_ready (CU11/R13/R19)
- install_layout must follow font_ready (CU11/R01/R09)
- install_pdf requires layout_ready or pdf_ready (CU11/R04/R10)
- install_raster must follow text_ready (CU11/R13/R15)

## Accepted Outputs
- export_ready: requires layout_ready or pdf_ready
- font_ready: requires runtime_ready and glyph_ready
- glyph_ready: requires runtime_ready
- layout_ready: requires font_ready
- pdf_ready: requires layout_ready or pdf_ready
- preview_ready: requires layout_ready
- print_ready: requires text_ready, raster_ready, and layout_ready
- raster_ready: requires text_ready
- screen_ready: not required for most outputs
- text_ready: requires font_ready

## Key Observations
- CU11/R05: install_glyph failed without runtime_ready
- CU11/R08: install_export failed without layout_ready
- CU11/R12: preview_ready failed without layout_ready
- CU11/R13: print_ready requires text_ready → raster_ready → print
- CU11/R19: text_ready is achievable without layout_ready
- CU11/R18: screen_ready is not required for text_ready
- CU11/R20: text_ready can be achieved independently

## Unresolved Dependencies
- install_print's exact prerequisites remain unclear (CU11/R14/R18)
- screen_ready's dependency status is unresolved (CU11/R06/R18)