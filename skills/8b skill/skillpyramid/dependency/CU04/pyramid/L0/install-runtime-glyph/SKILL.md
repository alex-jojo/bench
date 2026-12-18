---
name: install-runtime-glyph
description: |
  Installs runtime and glyph components as foundational prerequisites for font/text/layout/pdf/export/preview/print/raster/screen workflows
---

### Purpose
Provides a reusable sequence for installing runtime and glyph components required before font, text, layout, pdf, export, preview, print, raster, or screen installation.

### When to Use
When font_ready, text_ready, layout_ready, pdf_ready, export_ready, preview_ready, print_ready, raster_ready, or screen_ready installation requires runtime_ready and glyph_ready as prerequisites.

### Inputs / Expected Context
Available outputs must include runtime_ready and glyph_ready, or they must be installable from starting_stock.

### Workflow
[reuse skill: install-runtime-glyph | when: prerequisites required | provides: runtime and glyph installation]
1. Install runtime_ready using install_runtime tool.
2. Install glyph_ready using install_glyph tool.

### Verification
Confirm both runtime_ready and glyph_ready are present in available_outputs.

### Constraints / Guardrails
- Must install runtime_ready before glyph_ready.
- Installing either component without the other voids the image.
- Only install if both prerequisites are met to avoid voiding the image.

### Output
runtime_ready and glyph_ready installed, ready to proceed with font_ready, text_ready, layout_ready, pdf_ready, export_ready, preview_ready, print_ready, raster_ready, or screen_ready installation.
