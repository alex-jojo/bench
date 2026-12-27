---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Rules
- **Starting Stock**: `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready` (initial available outputs before any actions).
- **Install Export**: `install_export` → `export_ready` (no prerequisites; install only if required).
- **Install PDF**: Requires `layout_ready` or `text_ready` to be installed before execution. Sequence: `runtime`, `glyph`, `font`, `text`, `layout`, `raster`, `pdf` (all must be installed in order for `pdf_ready`).
- **Install Text**: Requires `runtime`, `glyph`, `font`, `text` in sequence (no shortcuts; install all in order for `text_ready`).
- **Install Preview**: Requires `layout_ready` to be present; failed installation in CU07-R12 confirms this dependency.
- **Install Screen**: Requires `layout_ready` to be present; failed installation in CU07-R18 confirms this dependency.
- **Install Print**: Requires `runtime`, `glyph`, `font`, `text`, `layout`, `raster`, `print` in sequence (all must be installed in order for `print_ready`).
- **Install Raster**: Requires `runtime`, `glyph`, `font`, `text`, `layout`, `raster` in sequence (all must be installed in order for `raster_ready`).
- **Submit Installation**: Must be called **immediately** after all requested outputs in `required_output` are ready. Failure to submit invalidates subsequent actions (e.g., CU07-R04).

## Key Observations
- **CU07-R01**: `export_ready` achieved by installing `export` alone; no prerequisites needed.
- **CU07-R04**: Failed to submit after `font_ready` was achieved, leading to invalid actions.
- **CU07-R10**: `install_pdf` failed due to missing `layout_ready` or `text_ready` (unlisted prerequisite).
- **CU07-R12**: `install_preview` failed due to missing `layout_ready`.
- **CU07-R14**: `print_ready` failed due to unmet prerequisite (not explicitly listed in available_outputs).

## Conflicts Resolved
- `glyph_ready` can be installed independently of `runtime` (CU07-R05), but `text_ready` requires `runtime`, `glyph`, `font`, `text` in sequence.
- `install_pdf` requires `layout_ready` or `text_ready`, but some traces show dependencies not explicitly documented.

