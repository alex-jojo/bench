---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Component Upgrade Skill

## Rules
### Prerequisites and Installation Order
1. **Runtime** must be installed first (no prerequisites). Produces `runtime_ready`.
2. **Glyph** requires `runtime_ready`. Produces `glyph_ready`.
3. **Font** requires `runtime_ready` and `glyph_ready`. Produces `font_ready`.
4. **Text** requires `runtime_ready`, `glyph_ready`, and `font_ready`. Produces `text_ready`.
5. **Layout** requires `runtime_ready`, `glyph_ready`, `font_ready`, and `text_ready`. Produces `layout_ready`.
6. **Raster** and **Screen** require `layout_ready`. Produces `raster_ready` or `screen_ready`.
7. **PDF** requires `layout_ready` and `raster_ready` (per CU07-R01, CU07-R04). Produces `pdf_ready`.
8. **Export** requires `pdf_ready` and `raster_ready` (per CU07-R01, CU07-R02). Produces `export_ready`.
9. **Preview** requires `layout_ready`, `screen_ready`, and `runtime_ready` (per CU07-R06, CU07-R11). Produces `preview_ready`.
10. **Print** requires `layout_ready`, `raster_ready`, and additional untested prerequisites (per CU07-R14). Produces `print_ready`.

### Terminal Acceptance
- Submit immediately when `required_output` is achieved (e.g., `text_ready` in CU07-R20). Delayed submission risks irreversible failure.
- Installations that skip prerequisites (e.g., Font without Glyph/Runtime, Text without Font) void the image (CU07-R03, CU07-R19).
- **Export**, **PDF**, and **Print** require sequential dependencies beyond their direct prerequisites (CU07-R01, CU07-R04, CU07-R14).

### Rejected Operations
- Installing **PDF** without `layout_ready` or `raster_ready` fails (CU07-R04, CU07-R16).
- Installing **Print** with only `font_ready`, `glyph_ready`, `layout_ready`, `runtime_ready`, and `text_ready` fails (CU07-R14).
- Installing **Preview** without `screen_ready` fails (CU07-R12).
- Installing **Screen** without `layout_ready` fails (CU07-R18).

### Starting Stock
- `runtime_ready` is preloaded in starting_stock for all cases (CU07-R05, CU07-R18).
- No other components are preloaded; all others must be installed sequentially.
