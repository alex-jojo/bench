---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Component Prerequisites and Dependencies

### Mandatory Prerequisites
1. **install_glyph** requires: `runtime_ready`
2. **install_font** requires: `runtime_ready` and `glyph_ready`
3. **install_text** requires: `runtime_ready`, `glyph_ready`, and `font_ready`
4. **install_layout** requires: `runtime_ready`
5. **install_pdf** requires: `runtime_ready`, `glyph_ready`, `font_ready`, and `layout_ready`
6. **install_export** requires: `runtime_ready`, `glyph_ready`, `font_ready`, `layout_ready`, and `pdf_ready`
7. **install_raster** requires: `runtime_ready`, `glyph_ready`, `font_ready`, and `text_ready`
8. **install_print** requires: `raster_ready`
9. **install_preview** requires: `runtime_ready`, `glyph_ready`, `font_ready`, `layout_ready`, `pdf_ready`, and `screen_ready`
10. **install_screen** requires: `layout_ready`

### Resolved Conflicts
- **install_screen** must have `layout_ready` (confirms CU11-R18/R20 failures where font/glyph alone failed)
- **install_preview** requires all six components (CU11-R11 success, CU11-R12/R16 failures with partial sets)
- **install_pdf** requires `layout_ready` (CU11-R04/R10 failures with missing layout)
- **install_export** requires `pdf_ready` (CU11-R01 success, CU11-R02/R08 failures without pdf)

### Unresolved Dependencies
- **install_export** may require additional unlisted prerequisites (CU11-R02/R08 failures despite meeting listed conditions)
- **install_pdf** may require unlisted prerequisites (CU11-R04/R10 failures with font/glyph/runtime/text)
- **install_print** may require components beyond `raster_ready` (CU11-R14 failure with font/glyph/layout/text)
- **install_preview** may require components beyond those listed (CU11-R12/R16 failures with partial sets)

## Execution Rules
1. **Starting Stock**: Assume `runtime_ready` is always present unless explicitly stated otherwise.
2. **Sequential Installation**: Install components in order of dependencies (Runtime → Glyph → Font → Text → Layout → PDF → Raster → Print → Screen → Preview).
3. **Submission**: Only call `submit_installation` when all required outputs are ready and no unresolved dependencies remain.
4. **Failure Handling**: Any installation attempt with missing prerequisites voids the image and ends the order.

## Key Observations
- **CU11-R01**: Successful export required sequential installation of runtime, glyph, font, layout, pdf, and export.
- **CU11-R11**: Preview succeeded only after installing runtime, glyph, font, layout, pdf, and screen.
- **CU11-R18/R20**: install_screen failed without `layout_ready` despite font/glyph present.
- **CU11-R04/R10**: install_pdf failed despite font/glyph/runtime/text, requiring `layout_ready`.
- **CU11-R02/R08**: install_export failed despite font/glyph/runtime/pdf, requiring additional unlisted prerequisites.
