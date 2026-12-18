---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Component upgrade skill

## Rules

### Starting Stock
The initial image includes `runtime_ready` as a pre-installed component. No other components are available unless explicitly installed.

### Required Output Production
- **`export_ready`**: Install `install_export` **only after** `layout_ready` is available (confirmed by CU09-R02 failure without `layout_ready`).
- **`layout_ready`**: Install `install_layout` directly without prerequisites (validated by CU09-R07 and CU09-R09).
- **`font_ready`**: Install `install_font` **only after** `glyph_ready` and `runtime_ready` are available (confirmed by CU09-R04 success sequence).
- **`text_ready`**: Install `install_text` **only after** `runtime_ready`, `glyph_ready`, and `font_ready` are available (evidenced by CU09-R11, CU09-R17, CU09-R19).
- **`print_ready`**: Install `install_print` **only after** `preview_ready` or `export_ready` is available (inferred from CU09-R14 failure without these).
- **`raster_ready`**: Install `install_raster` **only after** `pdf_ready` and `print_ready` are available (inferred from CU09-R16 failure without these).

### Optional Components
- `install_preview`, `install_screen`, `install_pdf`, and `install_export` can be installed in any order **if their prerequisites are met**, but their installation is unnecessary if their target outputs are not required (e.g., `install_print` is skipped if `preview_ready` is already available).

### Terminal Acceptance
Submission is valid **only when** the required output (`export_ready`, `text_ready`, etc.) is available. Other components may be present but are irrelevant to the target output (as seen in CU09-R01, CU09-R03).

### Prerequisite Enforcement
- Installing a component with missing prerequisites (e.g., `install_export` without `layout_ready`) permanently voids the image and ends the order (as in CU09-R02).
- Reinstalling a component that is already ready has no effect and costs a work unit (per public rules).

### Installation Order
- `runtime_ready` must precede `glyph_ready` when both are installed (observed in CU09-R05, CU09-R09), but this is not a strict dependency.
- `install_font` can succeed independently of `layout_ready` or `pdf_ready` (as in CU09-R03).

### Exceptions
- `install_preview` and `install_screen` can be installed after `text_ready` but are not required for the target output (CU09-R18, CU09-R20).
- `install_raster` requires `pdf_ready` and `print_ready` (inferred from CU09-R16 failure).

