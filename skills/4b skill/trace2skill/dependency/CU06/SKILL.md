---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Follow this installation sequence: runtime → glyph → font → text → layout → raster → print → screen → preview. Always inspect available_outputs before installing new components. DO NOT install components already present in available_outputs. Check remaining work units and calls after each installation. Submit only when all required outputs (export_ready, font_ready, glyph_ready, layout_ready, pdf_ready, preview_ready, print_ready, raster_ready, screen_ready, text_ready, runtime_ready) are explicitly confirmed ready in available_outputs.

### Warning
Installing a component with missing prerequisites voids the image. Always validate dependencies using the public rules before installation.

### Validation Steps
- Always inspect available_outputs before installing any component
- Verify that all required outputs are present in available_outputs before proceeding
- If required output is already ready, submit immediately
- Check prerequisite components (e.g., Layout, PDF) via `inspect` before installation
