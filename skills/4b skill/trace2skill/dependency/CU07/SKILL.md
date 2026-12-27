---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

1. Always verify prerequisites exist before installing any component using `inspect`
2. Install only components explicitly required for the target output (e.g., `export_ready`)
3. Use `inspect` regularly to track available outputs, remaining work units, and installation state
4. Submit immediately when all requested outputs are ready (e.g., `layout_ready`)
5. Install components in dependency order to ensure prerequisite availability
6. Reinspect after each installation to confirm availability of outputs and resource state
7. Avoid assumptions about component readiness; confirm via `inspect` before installation attempts
8. Confirm the target output is the primary focus of the work order
9. Check prerequisites before installation using the inspect tool
10. Focus only on components needed for the required output
11. Avoid reinstalling components already marked as ready
12. Do not install unnecessary components
13. Follow installation rules strictly to prevent invalid actions and image voids

Follow this sequence for required outputs: install_runtime → install_glyph → install_font → install_text → install_layout → install_raster → install_pdf → install_export. Verify prerequisites via `inspect` after each installation. Check starting_stock and target outputs to infer dependencies.

Submit only when all required outputs (export_ready, font_ready, text_ready, layout_ready, raster_ready, pdf_ready) are confirmed in available_outputs. Avoid installing components already in starting_stock unless part of the required_output chain.
