---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Component upgrade skill

## Rules
- For required_output `export_ready`: install `runtime`, `glyph`, `font`, `text`, `layout`, `pdf`, then `export` in sequence.
- For required_output `print_ready`: install `runtime`, `glyph`, `font`, `text`, `layout`, `raster`, then `print` in sequence.
- `install_font` and `install_glyph` produce their respective outputs directly without prerequisites.
- `install_print` requires `layout_ready` to be installed prior.
- `install_preview` has unresolved prerequisites; no confirmed dependency.
- Submit when all requested outputs are ready in available_outputs.

## Acceptance
- `export_ready` is accepted only after full sequence installation.
- `print_ready` is accepted only after full sequence installation.
- `font_ready` and `glyph_ready` are accepted directly from their respective installs.

## Key Observations
- CU06/R01: export_ready requires full sequence (runtime → glyph → font → text → layout → pdf → export).
- CU06/R13: print_ready requires layout → raster → print, not export.
- CU06/R03: install_font produces font_ready directly.
- CU06/R05: install_glyph produces glyph_ready directly.
- CU06/R14: install_print fails without layout_ready.
- CU06/R12: install_preview fails with unresolved prerequisites.
- CU06/R02: install_export fails without pdf_ready.

