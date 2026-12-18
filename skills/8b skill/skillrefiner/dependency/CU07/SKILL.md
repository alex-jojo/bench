---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Rules
- **install_pdf requires layout_ready, raster_ready, runtime_ready, glyph_ready, font_ready, text_ready** (confirmed by CU07-R09, CU07-R10, CU07-R16)
- **install_print requires preview_ready, export_ready, or raster_ready** (evidenced by CU07-R14 failure without these)
- **install_export requires glyph_ready, font_ready, text_ready, layout_ready, raster_ready** (trace CU07-R01, CU07-R09)
- **install_preview requires layout_ready** (confirmed by CU07-R12 failure without layout_ready)
- **install_screen requires runtime_ready, glyph_ready, font_ready, text_ready, layout_ready** (CU07-R17 shows success with these, but not strictly required)
- **install_layout requires runtime_ready, glyph_ready, font_ready, text_ready** (confirmed by CU07-R07, CU07-R09)
- **install_raster is a mandatory target output** (confirmed by CU07-R16 failure without raster_ready)
- **install_font can be installed independently** (CU07-R03 shows success without runtime/glyph dependencies)
- **install_glyph does not require runtime_ready** (CU07-R05 shows glyph installed third without runtime dependency verification)
- **install_runtime is installable standalone** (CU07-R05, CU07-R03)
- **install_text requires glyph_ready** (CU07-R02, CU07-R04, CU07-R20 show text installation depends on glyph)

## Prerequisites
- All components must be installed in sequence with explicit dependencies met before installation
- Missing prerequisites void the image permanently
- Submit only when all requested outputs are available in available_outputs

## Acceptance requirements
- **submit_installation** is terminal and requires all target outputs to be present
- No irreversible failures allowed before submission
- Work units are consumed only for installation attempts

## Unresolved dependencies
- **screen_ready** may not strictly require all prior components (CU07-R17 shows success with 6 prior components but not confirmed as mandatory)
- **export_ready** prerequisites are implied but not explicitly documented in traces

## Supported exceptions
- Independent legal installations can be reordered as long as dependencies are met
- Some components (e.g., runtime, glyph) can be installed out of sequence without failure

