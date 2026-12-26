---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Rules
### Sequential dependency chain
1. **Runtime** must be installed first (observed in all 4 successful traces: CU04-R01, CU04-R09, CU04-R13, CU04-R15). Failure to install Runtime first voids the image.
2. **Glyph** requires **Runtime** (CU04-R01, CU04-R13). install_glyph fails if runtime_ready is missing.
3. **Font** requires **Runtime + Glyph** (CU04-R01, CU04-R09). install_font fails if glyph_ready or runtime_ready is missing.
4. **Text** requires **Runtime + Glyph + Font** (CU04-R01, CU04-R19). install_text fails if any of these are missing.
5. **Layout** requires **Runtime + Glyph + Font + Text** (CU04-R01, CU04-R09). install_layout fails if text_ready or any prior component is missing.
6. **PDF** requires **Runtime + Glyph + Font + Text + Layout** (CU04-R01, CU04-R09). install_pdf fails if layout_ready or any prior component is missing.
7. **Raster** requires **Runtime + Glyph + Font + Text + Layout + PDF** (CU04-R15). install_raster fails if pdf_ready or any prior component is missing.
8. **Export** requires **Runtime + Glyph + Font + Text + Layout + PDF** (CU04-R01). install_export fails if pdf_ready or any prior component is missing.
9. **Print** requires **Runtime + Glyph + Font + Text + Layout + PDF + Raster** (CU04-R13). install_print fails if raster_ready or any prior component is missing.

### Conditional prerequisites
- **Runtime** must be installed before **Font**, **Glyph**, **Screen**, or **Preview** (CU04-R03, CU04-R11, CU04-R17). This is inferred from sequential success in positive traces but not universally confirmed.

### Unresolved dependencies
- **Export** requires **runtime_ready** and at least one additional unconfirmed component beyond those present in starting_stock (CU04-R02, CU04-R08). Failure occurs even with runtime_ready and layout_ready (CU04-R08).
- **PDF**, **Print**, **Preview**, and **Raster** require untested prerequisites beyond installed components (CU04-R04, CU04-R06, CU04-R12, CU04-R16). For example, PDF fails despite glyph_ready, font_ready, text_ready, and runtime_ready (CU04-R04).

### Terminal acceptance
- Submit only when all required outputs are ready (e.g., export_ready for Export, print_ready for Print). Submission ends the order.
- Any installation attempt with missing prerequisites voids the image and ends the order.
