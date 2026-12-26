---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Component Upgrade Skill

## Prerequisites and Installation Rules

### Foundational Dependencies
- **Runtime** must be installed first for all dependent components (evidenced in CU03-R01, R03, R09, R11, R13, R17, R19).

### Component-Specific Prerequisites
1. **Glyph** requires `runtime_ready` (CU03-R05, R07, R11, R13, R15, R17, R19).
2. **Font** requires `runtime_ready` and `glyph_ready` (CU03-R01, R03, R07, R09, R11, R13, R17, R19).
3. **Text** requires `runtime_ready`, `glyph_ready`, and `font_ready` (CU03-R01, R07, R09, R17, R19).
4. **Layout** requires `runtime_ready`, `glyph_ready`, `font_ready`, and `text_ready` (CU03-R01, R07).
5. **PDF** requires `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, and `layout_ready` (CU03-R01, R09).
6. **Export** requires `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, and `pdf_ready` (CU03-R01).
7. **Raster** requires `runtime_ready`, `glyph_ready`, and `font_ready` (CU03-R03, R11, R13, R15).
8. **Screen** requires `runtime_ready`, `glyph_ready`, `font_ready`, and `raster_ready` (CU03-R11, R17).
9. **Preview** requires `runtime_ready`, `glyph_ready`, `font_ready`, `raster_ready`, and `screen_ready` (CU03-R11).
10. **Print** requires `runtime_ready`, `glyph_ready`, `font_ready`, and `raster_ready` (CU03-R13).

### Terminal Acceptance Conditions
- **export_ready**: Achieved only after installing `runtime`, `glyph`, `font`, `text`, `layout`, and `pdf` (CU03-R01). Submit after all are ready.
- **pdf_ready**: Achieved after `runtime`, `glyph`, `font`, `text`, and `layout` (CU03-R09). Submit after installation.
- **preview_ready**: Requires `runtime`, `glyph`, `font`, `raster`, and `screen` (CU03-R11). Submit only after all are ready.
- **print_ready**: Requires `runtime`, `glyph`, `font`, and `raster` (CU03-R13). Submit after installation.
- **screen_ready**: Requires `runtime`, `glyph`, `font`, and `raster` (CU03-R17). Submit after installation.

### Rejected Operations
- **install_export** fails if any of `runtime`, `glyph`, `font`, `text`, `layout`, or `pdf` are missing (CU03-R02, R10).
- **install_pdf** fails if `layout_ready` is missing (CU03-R10).
- **install_preview** fails if `raster_ready` or `screen_ready` are missing (CU03-R06, R12, R16).
- **install_screen** fails if `raster_ready` is missing (CU03-R18, R20).

### Starting Stock
- `runtime_ready` is present in starting_stock for all traces (CU03-R01, R02, R03, R04, R05, R06, R07, R08, R09, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20). Other components are absent initially.

### Terminal Acceptance
- Submit only when all required outputs are ready and no voiding has occurred. A failed installation (e.g., `install_export` in CU03-R02) voids the image and ends the order.

### Key Observations
- **CU03-R01**: Export requires six prior components (including PDF). No voiding occurred.
- **CU03-R02**: Export failed despite `runtime`, `glyph`, `font` being present (missing `pdf`).
- **CU03-R11**: Preview requires `screen_ready`, which depends on `raster_ready`.
- **CU03-R18**: Screen failed despite `runtime`, `glyph`, `font` (missing `raster`).
- **CU03-R10**: PDF failed despite `runtime`, `glyph`, `font` (missing `layout`).
- **CU03-R06**: Preview failed despite `font`, `glyph`, `text`, `runtime` (missing `raster`, `screen`).
