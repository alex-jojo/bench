---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Installation Prerequisites
### Required dependencies for each component:
- **install_export** requires `pdf_ready`
- **install_pdf** requires `layout_ready` and `text_ready`
- **install_layout** requires `runtime_ready`, `glyph_ready`, `font_ready`, and `text_ready`
- **install_text** requires `font_ready`
- **install_font** requires `glyph_ready`
- **install_glyph** requires `runtime_ready`
- **install_screen** requires `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, and `raster_ready`
- **install_preview** requires `font_ready`, `glyph_ready`, `text_ready`, `runtime_ready` (but may have unresolved dependencies)
- **install_print** requires explicit `install_print` action (no prerequisites defined)

## Rejected Operations
- Installing `export_ready` without `pdf_ready` (CU05-R02, CU05-R10)
- Installing `pdf_ready` without `layout_ready` and `text_ready` (CU05-R04, CU05-R09)
- Installing `layout_ready` without `runtime_ready`, `glyph_ready`, `font_ready`, or `text_ready` (CU05-R07)
- Installing `text_ready` without `font_ready` (CU05-R19)
- Installing `font_ready` without `glyph_ready` (CU05-R03)
- Installing `glyph_ready` without `runtime_ready` (CU05-R05)
- Installing `screen_ready` without `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, or `raster_ready` (CU05-R17, CU05-R18, CU05-R20)
- Installing `preview_ready` with only `font_ready`, `glyph_ready`, `text_ready`, and `runtime_ready` (CU05-R06, CU05-R08, CU05-R12, CU05-R16)
- Installing `print_ready` without `install_print` (CU05-R14)

## Terminal Acceptance
- Submit only when all required outputs are ready and no unresolved dependencies remain.
- `export_ready` is valid only if `pdf_ready` is achieved via `layout_ready` and `text_ready` (CU05-R01).
- `screen_ready` is valid only if all five prerequisites are met (CU05-R17).
- `preview_ready` is blocked by an unresolved dependency (CU05-R06, CU05-R08, CU05-R12, CU05-R16).
- `print_ready` is valid only if `install_print` is executed (CU05-R14).

## Unresolved Branches
- The exact missing prerequisite for `preview_ready` remains unidentified despite meeting `font_ready`, `glyph_ready`, `text_ready`, and `runtime_ready` (CU05-R06, CU05-R08, CU05-R12, CU05-R16).
- `screen_ready` may have an additional untested prerequisite beyond the five listed (CU05-R18, CU05-R20).