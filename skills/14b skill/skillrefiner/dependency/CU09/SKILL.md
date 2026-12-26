---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Component upgrade skill

## Rules
### Prerequisites and Installation Order
1. **Runtime** must be installed first before any of the following components: glyph, font, text, screen, preview (supported by CU09-R03, R05, R11, R17, R19).
2. **install_export** requires: runtime_ready, glyph_ready, font_ready, layout_ready, pdf_ready (supported by CU09-R01). Unresolved: may require additional untested prerequisites (CU09-R02, R08).
3. **install_print** requires: runtime_ready, glyph_ready, font_ready, layout_ready, pdf_ready, raster_ready (supported by CU09-R13). Unresolved: may require additional untested prerequisites (CU09-R14).
4. **install_preview** requires: runtime_ready, glyph_ready, font_ready, text_ready, screen_ready (supported by CU09-R11). Unresolved: may require layout_ready or pdf_ready (CU09-R12).

### Terminal Acceptance
- Submit only when all required outputs are ready in available_outputs (e.g., export_ready for Export task).
- Installation attempts that trigger 'missing_processing_prerequisite' void the image and end the order (e.g., CU09-R02, R04, R06).

### Starting Stock
- Initial state includes only runtime_ready (as per CU09-R01, R03, R05, R07, R09, R11, R13, R15, R17, R19).
- No other components are pre-installed.

### Rejected Operations
- Any install attempt that violates prerequisites (e.g., installing glyph without runtime) or triggers 'missing_processing_prerequisite' is rejected (CU09-R02, R04, R06, R08, R12, R14, R16, R18, R20).