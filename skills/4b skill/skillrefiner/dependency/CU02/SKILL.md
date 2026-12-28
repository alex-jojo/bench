---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Component upgrade skill

## Rules
- The required_output must be installed as the final component in the sequence, with all other components installed before it. This ensures submission is possible only when all requested outputs are ready.
- install_runtime must be completed before install_glyph can be installed.
- install_layout requires runtime_ready, glyph_ready, font_ready, and text_ready to be installed before it.
- install_text requires runtime_ready, glyph_ready, and font_ready to be installed before it.
- install_preview is only valid if install_print is installed, which requires install_raster to be installed.
- install_screen is only valid if layout_ready or text_ready is confirmed present in available_outputs.
- If the required_output can be achieved directly without missing prerequisites, it satisfies the work order.

## Acceptance Criteria
- Submit_installation is called only when all requested outputs (including required_output) are ready.
- No installation attempt is made on a component that is already ready or with missing prerequisites.

## Key Observations
- CU02/R01: required_output (export_ready) is installed last and submission occurs after all components are ready.
- CU02/R03: install_runtime is installed before install_glyph, with runtime_ready available before glyph_ready.
- CU02/R07: layout_ready requires runtime, glyph, font, and text to be installed first.
- CU02/R14: preview_ready requires print_ready, which requires raster_ready.
- CU02/R18: screen_ready requires layout_ready or text_ready to be confirmed present.
- CU02/R15: raster_ready alone triggers submission when no other components are needed.

## Notes
- Installations are single-use and void the image if attempted on already-ready components or with missing prerequisites.
- Reordering of independent installations is allowed as long as dependencies are met.
- Submit_installation ends the work order when all required outputs are ready.