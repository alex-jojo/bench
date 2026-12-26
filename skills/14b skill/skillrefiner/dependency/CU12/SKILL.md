---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Rules
### Prerequisites by component
- **install_runtime**:
  - No prerequisites
  - Produces: runtime_ready
- **install_glyph**:
  - Requires: runtime_ready
  - Produces: glyph_ready
- **install_font**:
  - Requires: runtime_ready and glyph_ready
  - Produces: font_ready
- **install_text**:
  - Requires: runtime_ready, glyph_ready, font_ready
  - Produces: text_ready
- **install_layout**:
  - Requires: runtime_ready, glyph_ready, font_ready
  - Produces: layout_ready
- **install_raster**:
  - Requires: runtime_ready, glyph_ready, font_ready, text_ready
  - Produces: raster_ready
- **install_screen**:
  - Requires: runtime_ready, glyph_ready, font_ready, text_ready, raster_ready
  - Produces: screen_ready
- **install_preview**:
  - Requires: runtime_ready, glyph_ready, font_ready, text_ready, raster_ready, screen_ready, export_ready
  - Produces: preview_ready
- **install_pdf**:
  - Requires: layout_ready
  - Produces: pdf_ready
- **install_print**:
  - Requires: runtime_ready, glyph_ready, font_ready, text_ready, raster_ready
  - Produces: print_ready
- **install_export**:
  - Requires: font_ready, glyph_ready (conflict: CU12-R02 failed with font/glyph/runtime_ready present)
  - Produces: export_ready

### Terminal acceptance
- **submit_installation**:
  - Requires: All required_output components present in available_outputs
  - Ends the work order

### Rejected operations
- Any installation attempted without meeting prerequisites voids the image (e.g., install_pdf without layout_ready, install_screen without raster_ready)
- install_export fails if export_ready is not explicitly present (CU12-R02, CU12-R16)

### Starting stock
- Initial available_outputs include runtime_ready (from CU12-R01/R03/R05/R07/R09/R11/R13/R15/R17/R19)
- Other components (glyph_ready, font_ready, etc.) are not present initially

### Unresolved dependencies
- **install_export**: Conflicting evidence (CU12-R02: failed with font/glyph/runtime_ready; Cluster 100: claims font/glyph sufficient)
- **install_screen**: Additional prerequisites beyond raster_ready (CU12-R18/R20)
