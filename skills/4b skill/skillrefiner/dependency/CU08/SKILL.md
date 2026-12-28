---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Component upgrade skill

## Rules
- **export_ready**: Install `install_export` directly. No prerequisites required, but failure may occur if unmet dependencies (e.g., layout_ready or pdf_ready) are missing, as seen in CU08-R02/R08.
- **pdf_ready**: Install in sequence: `install_runtime`, `install_glyph`, `install_font`, `install_text`, `install_layout`, `install_raster`, `install_pdf`. Requires `layout_ready` for `install_pdf` (CU08-R10/R16).
- **font_ready**: Requires `install_glyph` (which requires `install_runtime`). No direct dependency on other components.
- **text_ready**: Requires `install_font` and `install_glyph` (both requiring `install_runtime`). No direct dependency on other components.
- **preview_ready**: Requires `layout_ready` (CU08-R12/R18).
- **screen_ready**: Requires `layout_ready` (CU08-R18).
- **raster_ready**: Requires `pdf_ready` (CU08-R16/R20).
- **install_order**: Install all required components in any order as long as prerequisites are met (e.g., runtime → glyph → font → text → layout → raster → pdf).
- **submit_installation**: Only allowed when all requested outputs are explicitly ready (e.g., `export_ready`, `pdf_ready` in CU08-R01/R09).

## Key Observations
- **CU08-R02/R08**: `install_export` fails without `layout_ready` or `pdf_ready`, despite `font_ready` and `text_ready` being installed.
- **CU08-R10/R16**: `install_pdf` fails without `layout_ready`, confirming it as a prerequisite.
- **CU08-R12/R18**: `install_preview` and `install_screen` fail without `layout_ready`, confirming it as a prerequisite.
- **CU08-R01/R09**: `export_ready` and `pdf_ready` are achieved via direct installation or full sequence, respectively.
- **CU08-R11/R17**: Components can be installed in any order as long as prerequisites are met (e.g., `install_screen` succeeds without `preview`).