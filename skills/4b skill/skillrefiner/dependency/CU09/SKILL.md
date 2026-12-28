---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Component Upgrade Skill

## Rules
- install_glyph requires runtime_ready to be present in available_outputs
- install_export requires layout_ready to be present in available_outputs
- install_pdf requires font_ready, layout_ready, and text_ready to be present in available_outputs
- install_print requires layout_ready, text_ready, and runtime_ready to be present in available_outputs
- install_raster requires layout_ready, pdf_ready, and text_ready to be present in available_outputs
- install_screen requires layout_ready and text_ready to be present in available_outputs
- install_preview can be installed alone without prior components
- required_output 'export_ready' mandates installing components in the order: runtime → glyph → font → layout → pdf → export
- required_output 'pdf_ready' requires installing pdf after layout
- required_output 'preview_ready' can be achieved by installing preview alone
- required_output 'print_ready' requires layout_ready, text_ready, and runtime_ready
- required_output 'raster_ready' requires layout_ready, pdf_ready, and text_ready
- required_output 'screen_ready' requires layout_ready and text_ready

## Acceptance Criteria
- submit_installation can only be called when all requested outputs are ready
- install attempts with missing prerequisites permanently void the image
- each installation tool produces exactly one output
- install actions are single-use and irreversible

## Exceptions
- preview_ready can be achieved without prior components (validated in CU09/R11)
- install_pdf requires font_ready, layout_ready, and text_ready (unresolved in CU09/R04/R10)
- install_print requires layout_ready, text_ready, and runtime_ready (validated in CU09/R06/R14)
- install_raster requires layout_ready, pdf_ready, and text_ready (validated in CU09/R16/R20)
- install_screen requires layout_ready and text_ready (validated in CU09/R18)

## Key Observations
- CU09/R02: install_export failed without layout_ready
- CU09/R04: install_pdf failed without font_ready, layout_ready, and text_ready
- CU09/R06: install_print failed without layout_ready, text_ready, and runtime_ready
- CU09/R11: install_preview succeeded without prior components
- CU09/R16: install_raster failed without layout_ready, pdf_ready, and text_ready
- CU09/R18: install_screen failed without layout_ready and text_ready

## Confirmed Dependencies
- runtime_ready is prerequisite for glyph_ready
- layout_ready is prerequisite for export_ready and pdf_ready
- font_ready is prerequisite for pdf_ready
- text_ready is prerequisite for print_ready, raster_ready, and screen_ready
- pdf_ready is prerequisite for export_ready and raster_ready
