---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Prerequisites and Dependencies
### Mandatory Order Chains
1. **Runtime → Glyph → Font → Text → Layout → Screen → Preview**
   - *Evidence*: CU01-R01, CU01-R03, CU01-R07, CU01-R11, CU01-R17, CU01-R19
   - *Failure cases*: CU01-R06 (Preview failed without Layout), CU01-R12 (Preview failed without Layout), CU01-R18 (Screen failed without Layout)

2. **Runtime → Glyph → Raster → Print**
   - *Evidence*: CU01-R05, CU01-R13, CU01-R15

3. **Runtime → Glyph → Font → Text → Screen**
   - *Evidence*: CU01-R17

### Unresolved Prerequisites
- **PDF** requires untested prerequisites (likely Layout or Export)
  - *Evidence*: CU01-R04, CU01-R10, CU01-R16, CU01-R20 (PDF failed without Layout/Export)
- **Export** requires untested prerequisites
  - *Evidence*: CU01-R02, CU01-R14 (Export failed without Layout/PDF)

## Rejected Operations
- **Install Font without Glyph**: Fails (CU01-R03, CU01-R19)
- **Install Text without Font**: Fails (CU01-R19)
- **Install Screen without Layout**: Fails (CU01-R18)
- **Install Preview without Screen**: Fails (CU01-R06, CU01-R11)
- **Install PDF without Layout/Export**: Fails (CU01-R04, CU01-R10, CU01-R16, CU01-R20)

## Terminal Acceptance
- **Submit when**: All required outputs are ready (e.g., export_ready, pdf_ready, print_ready, etc.)
- **Image voiding**: Occurs on any invalid installation attempt (e.g., missing prerequisites)

## Starting Stock
- **runtime_ready** is preloaded in all cases
- **No other components** are preloaded (e.g., glyph_ready, font_ready, etc.)

## Feasible Path Example
1. `install_runtime` (produces runtime_ready)
2. `install_glyph` (produces glyph_ready)
3. `install_font` (produces font_ready)
4. `install_text` (produces text_ready)
5. `install_layout` (produces layout_ready)
6. `install_screen` (produces screen_ready)
7. `install_preview` (produces preview_ready)
8. `submit_installation` (ends order)
