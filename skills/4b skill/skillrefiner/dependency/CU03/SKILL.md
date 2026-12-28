---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Component Upgrade Skill

## Rules
- **Required Output Installation**: Install `export_ready` via `install_export`, `pdf_ready` via `install_pdf`, and `print_ready` via `install_print`. Other components may be installed in any order as long as required components are present.
- **Font Dependency**: `install_font` requires `install_runtime` and `install_glyph` to be completed prior.
- **Raster Dependency**: `install_raster` requires `install_runtime`, `install_glyph`, and `install_font`.
- **Screen Dependency**: `install_screen` requires `install_runtime`, `install_glyph`, `install_font`, `install_raster`, and `install_layout`.
- **Preview Dependency**: `install_preview` requires `install_runtime`, `install_glyph`, `install_font`, `install_raster`, `install_screen`, and `install_layout` (missing_processing_prerequisite not explicitly identified).
- **Text Dependency**: `install_text` requires `install_runtime`, `install_glyph`, and `install_font`.
- **Submission**: Submit when all required outputs are ready. Installation attempts void the image if prerequisites are unmet.

## Key Observations
- Trace CU03-R18: `install_screen` failed due to missing `layout_ready` (CU03-R18).
- Trace CU03-R20: `install_screen` failed after `text_ready` without `layout_ready` (CU03-R20).
- Trace CU03-R06: `install_preview` failed despite installed components (CU03-R06).
- Trace CU03-R08: `install_preview` failed despite `layout_ready` (CU03-R08).

## Conflicts Resolved
- `install_screen` requires `layout_ready` (cluster 101) overrides prior dependency rules.
- `install_preview` requires missing_processing_prerequisite (cluster 103) unresolved.
