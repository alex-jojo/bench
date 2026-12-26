---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Prerequisites and Dependencies
### Foundational Prerequisites
- **install_runtime** must be executed before any other component. (Evidence: CU10-R01, CU10-R09, CU10-R13, CU10-R15)

### Intermediate Dependencies
- **install_glyph** requires **runtime_ready**. (Evidence: CU10-R01, CU10-R05, CU10-R07)
- **install_font** requires **glyph_ready** and **runtime_ready**. (Evidence: CU10-R03, CU10-R07, CU10-R11)
- **install_layout** requires **font_ready** and **runtime_ready**. (Evidence: CU10-R07, CU10-R11, CU10-R17)
- **install_screen** requires **layout_ready** and **font_ready**. (Evidence: CU10-R11, CU10-R17; Conflict: CU10-R18/R20 failed with runtime_ready, font_ready, glyph_ready)
- **install_preview** requires **layout_ready** and **font_ready**. (Evidence: CU10-R11; Conflict: CU10-R06 failed with runtime_ready, font_ready, glyph_ready)
- **install_text** requires **font_ready** and **runtime_ready**. (Evidence: CU10-R03, CU10-R09, CU10-R19)

### Higher-Level Dependencies
- **install_export** requires **layout_ready**, **raster_ready**, and **font_ready**. (Evidence: CU10-R02/R08 failed without raster_ready; CU10-R01 succeeded after raster_ready)
- **install_pdf** requires **layout_ready**, **raster_ready**, and **font_ready**. (Evidence: CU10-R04/R10 failed without raster_ready; CU10-R09 succeeded after raster_ready)
- **install_print** requires **export_ready**. (Evidence: CU10-R14 failed without export_ready)
- **install_raster** requires **runtime_ready**. (Evidence: CU10-R01, CU10-R09, CU10-R13, CU10-R15; Conflict: CU10-R16 failed without raster_ready despite runtime_ready)

## Rejected Operations
- **install_export** fails if **raster_ready** or **layout_ready** is missing. (Evidence: CU10-R02, CU10-R08)
- **install_pdf** fails if **raster_ready** or **layout_ready** is missing. (Evidence: CU10-R04, CU10-R10, CU10-R16)
- **install_print** fails if **export_ready** is missing. (Evidence: CU10-R14)
- **install_screen** fails if **layout_ready** is missing. (Evidence: CU10-R18, CU10-R20)
- **install_preview** fails if **layout_ready** is missing. (Evidence: CU10-R06, CU10-R12)

## Terminal Acceptance
- **submit_installation** succeeds only when all required outputs are ready without voiding the image. (Evidence: CU10-R01, CU10-R09, CU10-R11, CU10-R17)
- Any installation attempt on an already-ready component or with missing prerequisites voids the image and ends the order. (Evidence: CU10-R02, CU10-R04, CU10-R14)

## Unresolved Dependencies
- **install_screen** and **install_preview** may require **text_ready** beyond **layout_ready** and **font_ready**. (Evidence: CU10-R18/R20 failed despite runtime_ready, font_ready, glyph_ready)
- **install_raster** may require **layout_ready** or **font_ready** in addition to **runtime_ready**. (Evidence: CU10-R16 failed without raster_ready despite runtime_ready)
- **install_export** may require **text_ready** or **print_ready** beyond **layout_ready**, **raster_ready**, and **font_ready**. (Evidence: CU10-R08 failed after layout_ready)
