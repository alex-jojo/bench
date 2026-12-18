---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Component upgrade skill

## Rules

### Starting Stock
Available outputs include: runtime_ready, glyph_ready, font_ready, text_ready, layout_ready, pdf_ready, print_ready, raster_ready, screen_ready, preview_ready, export_ready.

### Prerequisites
- **install_export**: Requires runtime_ready, glyph_ready, font_ready, text_ready, layout_ready, pdf_ready, and print_ready (in sequence) to avoid 'missing_processing_prerequisite' errors (CU05-R14, CU05-R01).
- **install_pdf**: Requires layout_ready and text_ready (CU05-R04, CU05-R10).
- **install_screen**: Requires layout_ready, text_ready, and export_ready (CU05-R18, CU05-R20).
- **install_preview**: Requires font_ready, glyph_ready, text_ready, runtime_ready, and an additional untested component (CU05-R06, CU05-R12).
- **install_raster**: No prerequisites (CU05-R16).
- **install_print**: No prerequisites (CU05-R13).

### Installation Order
1. **install_runtime** (first step in all successful paths) to unlock subsequent components (CU05-R03, CU05-R05, CU05-R11).
2. **install_glyph** after runtime_ready (CU05-R07, CU05-R19).
3. **install_font** after glyph_ready and runtime_ready (CU05-R07, CU05-R19).
4. **install_text** after font_ready and runtime_ready (CU05-R07, CU05-R19).
5. **install_layout** after text_ready (CU05-R07, CU05-R08).
6. **install_pdf** after layout_ready and text_ready (CU05-R04, CU05-R10).
7. **install_export** after runtime, glyph, font, text, layout, pdf, and print_ready (CU05-R01, CU05-R14).
8. **install_screen** after layout, text, and export (CU05-R18, CU05-R20).

### Terminal Acceptance
- Submit when all required outputs (e.g., export_ready, raster_ready) are in available_outputs and no prerequisites are missing (CU05-R01, CU05-R13, CU05-R16).
- Avoid installing components with missing prerequisites (e.g., install_export without print_ready) to prevent irreversible voiding (CU05-R14, CU05-R02).

### Exceptions
- **install_preview**: Unresolved dependency; may require additional components beyond font, glyph, text, and runtime (CU05-R06, CU05-R12).
- **install_screen**: Requires layout, text, and export_ready, but text_ready alone is insufficient (CU05-R18, CU05-R20).

### Conflicts
- **Export prerequisites**: Cluster 0 (sequence) vs. Cluster 100 (print_ready). Resolved by requiring both sequence and print_ready (CU05-R14).
- **PDF prerequisites**: Cluster 101 (layout and text) confirmed by CU05-R04, CU05-R10.

