---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Rules
- **Install `raster_ready` alone** to achieve required_output (CU04-R15), but other components like `export_ready` require prerequisites.
- **Install `screen_ready`** only after `runtime_ready` and `glyph_ready` (CU04-R17).
- **Install `layout_ready`** requires `runtime_ready`, `glyph_ready`, `font_ready`, and `text_ready` (CU04-R07).
- **Install `text_ready`** requires `font_ready` and `glyph_ready` (CU04-R20).
- **Install `preview_ready`** requires `screen_ready` (CU04-R11).
- **Install `print_ready`** requires `export_ready` or `raster_ready` (CU04-R14).
- **Install `pdf_ready`** requires at least one untested prerequisite beyond `runtime_ready` and `glyph_ready` (CU04-R10).
- **Install `export_ready`** requires components beyond `runtime_ready` and `screen_ready` (CU04-R02).
- **Submission** is valid only when all requested outputs are ready (CU04-R01, CU04-R09, CU04-R13, CU04-R15).

## Prerequisites
- `install_font` and `install_glyph` must precede `install_text` (CU04-R20).
- `install_runtime` and `install_glyph` must precede `install_screen` (CU04-R17).
- `install_runtime`, `install_glyph`, `install_font`, and `install_text` must precede `install_layout` (CU04-R07).

## Acceptance requirements
- **Terminal acceptance** requires all requested outputs to be in `available_outputs` (CU04-R01, CU04-R09, CU04-R13, CU04-R15).
- **Irreversible failure** occurs if a component is installed with missing prerequisites (e.g., `install_export` without required dependencies, CU04-R02).
- **Independent installations** may be reordered if components are not prerequisites for each other (e.g., `install_runtime` first, CU04-R03).

## Unresolved dependencies
- `text_ready` dependencies may include components beyond `font_ready` and `glyph_ready` (CU04-R19).
- `pdf_ready` requires at least one untested prerequisite (CU04-R10).

## Workflow
1. Use `inspect` to confirm `available_outputs` and remaining resources.
2. Install components in dependency order, ensuring prerequisites are met.
3. Submit when all requested outputs are ready.

