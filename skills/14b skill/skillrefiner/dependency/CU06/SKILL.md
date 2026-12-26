---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Prerequisites and Dependencies
### Mandatory Prerequisites
- **install_export** requires `pdf_ready` && `layout_ready` (CU06-R01, CU06-R02)
- **install_pdf** requires `runtime_ready` && `glyph_ready` && `font_ready` && `text_ready` && `layout_ready` (CU06-R09, CU06-R10, CU06-R18) **but additional unlisted prerequisites exist** (CU06-R04, CU06-R10, CU06-R18)
- **install_print** requires `raster_ready` && `layout_ready` (CU06-R13, CU06-R14, CU06-R16)
- **install_glyph** requires `runtime_ready` (CU06-R03, CU06-R05)
- **install_text** requires `runtime_ready` && `font_ready` && `glyph_ready` (CU06-R07, CU06-R19)
- **install_layout** requires `text_ready` (CU06-R07, CU06-R19)
- **install_preview** requires `runtime_ready` && `glyph_ready` && `font_ready` && `screen_ready` (CU06-R11)
- **install_raster** requires `runtime_ready` && `glyph_ready` && `font_ready` && `text_ready` && `layout_ready` (CU06-R15)
- **install_screen** requires `runtime_ready` && `glyph_ready` && `font_ready` (CU06-R17)

### Unresolved Dependencies
- **install_pdf** has unresolved prerequisites beyond `{font_ready, glyph_ready, runtime_ready}` (CU06-R04, CU06-R10, CU06-R18)
- **install_preview** may require `layout_ready` or `raster_ready` (CU06-R08, CU06-R12) but no definitive rule exists
- **install_print** failed despite `layout_ready` in CU06-R16, suggesting additional unmet prerequisites

## Starting Stock
- `runtime_ready` is present in starting_stock for all traces (CU06-R01, CU06-R03, CU06-R05, etc.)

## Successful Operations
- **install_runtime** must be executed first in all successful sequences (CU06-R01, CU06-R03, CU06-R05, CU06-R07, CU06-R09, CU06-R11, CU06-R13, CU06-R15, CU06-R17, CU06-R19)
- **install_glyph** → **install_font** → **install_text** → **install_layout** forms a sequential dependency chain in successful cases (CU06-R07, CU06-R09, CU06-R19)
- **submit_installation** succeeds only when all required outputs are explicitly ready (CU06-R01, CU06-R03, CU06-R07, CU06-R11, CU06-R13, CU06-R17, CU06-R19)

## Rejected Operations
- **install_export** fails if `pdf_ready` or `layout_ready` are missing (CU06-R02, CU06-R08, CU06-R12)
- **install_pdf** fails if `{font_ready, glyph_ready, runtime_ready}` are insufficient (CU06-R04, CU06-R10, CU06-R18)
- **install_print** fails if `raster_ready` or `layout_ready` are missing (CU06-R14, CU06-R16)
- **install_preview** fails if `screen_ready` is missing (CU06-R12) or other unconfirmed prerequisites (CU06-R08)
- **install_raster** fails if `layout_ready` is missing (CU06-R20)

## Terminal Acceptance
- **submit_installation** must be called only when all required outputs are explicitly present in available_outputs (CU06-R01, CU06-R03, CU06-R07, CU06-R11, CU06-R13, CU06-R17, CU06-R19)
- Installation attempts with missing prerequisites void the image irreversibly (CU06-R02, CU06-R04, CU06-R08, CU06-R10, CU06-R12, CU06-R14, CU06-R16, CU06-R18, CU06-R20)
- Work units are consumed only during installation attempts (not inspection or submission) (public rules)
