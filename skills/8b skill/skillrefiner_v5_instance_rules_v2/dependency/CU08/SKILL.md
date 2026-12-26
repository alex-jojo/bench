---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Component upgrade skill

## Rules
- **Runtime prerequisite**: Install `runtime_ready` first. All subsequent components (glyph, font, text, layout, preview, print, screen, export, pdf) depend on runtime being installed first. (Supported by CU08-R03, CU08-R05, CU08-R07, CU08-R11, CU08-R19)
- **Glyph prerequisite**: Install `glyph_ready` after `runtime_ready`. All components except runtime depend on glyph being installed first. (Supported by CU08-R03, CU08-R05, CU08-R07, CU08-R11, CU08-R19)
- **Layout prerequisite**: Install `layout_ready` after `glyph_ready` and `runtime_ready`. Required for `export_ready`, `preview_ready`, `print_ready`, and `screen_ready`. (Supported by CU08-R02, CU08-R08, CU08-R14, CU08-R12)
- **Raster mandatory**: Install `raster_ready` before submission. Missing raster causes task failure (CU08-R16, CU08-R10, CU08-R12, CU08-R18)
- **Required output final**: Submit only when the requested output is the last installed component in the sequence. (Supported by CU08-R01, CU08-R09, CU08-R13, CU08-R15, CU08-R17)
- **Dependency chain**: Install components in order: `runtime_ready` → `glyph_ready` → `layout_ready` → `text_ready` → `font_ready` → `raster_ready` → `pdf_ready`/`export_ready`/`print_ready`/`screen_ready`/`preview_ready`. (Supported by CU08-R01, CU08-R09, CU08-R13, CU08-R15, CU08-R17)
- **Independent reordering**: Non-dependent components (e.g., `font_ready` and `text_ready`) may be reordered. (Supported by CU08-R07, CU08-R19)

## Exceptions
- **PDF prerequisites**: Uncertain dependencies for `pdf_ready` (CU08-R10, CU08-R16)
- **Screen/print**: May require `layout_ready` (CU08-R14, CU08-R12)

## Acceptance
- Submit when: `raster_ready` is installed, required output is last, and all dependencies are met. (Supported by CU08-R15, CU08-R17, CU08-R13)
