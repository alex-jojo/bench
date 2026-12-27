---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Component upgrade skill

## Rules
- install_export requires runtime_ready, glyph_ready, font_ready, text_ready, layout_ready, and pdf_ready in sequence
- install_font produces font_ready directly with no prerequisites
- install_layout requires runtime_ready and glyph_ready
- install_pdf requires layout_ready and export_ready
- install_preview requires layout_ready and pdf_ready
- install_screen produces screen_ready directly with no prerequisites
- install_runtime produces runtime_ready directly with no prerequisites
- install_glyph requires runtime_ready
- install_text requires font_ready and glyph_ready
- submit_installation is valid when all requested outputs are ready

## Starting Stock
- runtime_ready

## Successful Operations
- install_font
- install_runtime
- install_layout
- install_preview
- install_screen
- install_text

## Rejected Operations
- install_export (missing layout_ready)
- install_pdf (missing layout_ready or export_ready)
- install_preview (missing layout_ready or pdf_ready)

## Terminal Acceptance
- All requested outputs must be ready for submission

## Key Observations
- CU05/R02: export_ready failed without layout_ready
- CU05/R04: pdf_ready failed without layout_ready or export_ready
- CU05/R06: preview_ready failed without layout_ready or pdf_ready
- CU05/R10: pdf_ready failed without layout_ready or export_ready
- CU05/R12: preview_ready failed without layout_ready or pdf_ready
- CU05/R14: export_ready failed without layout_ready
- CU05/R16: preview_ready failed without layout_ready or pdf_ready
- CU05/R18: screen_ready failed without runtime_ready or glyph_ready
- CU05/R20: screen_ready failed without runtime_ready or glyph_ready

## Conflicts Resolved
- layout_ready is a prerequisite for export_ready (CU05/R02)
- pdf_ready requires layout_ready and export_ready (CU05/R04, CU05/R10)
- preview_ready requires layout_ready and pdf_ready (CU05/R06, CU05/R12, CU05/R16)
- install_screen does not require prior components (CU05/R17)
