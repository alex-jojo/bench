---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Verify starting_stock and target outputs first. Install components in this order: runtime_ready → glyph_ready → font_ready → layout_ready → pdf_ready → raster_ready → print_ready. Export must be installed last using install_export. Monitor work_units throughout installation: maintain at least 2 units buffer for submission. Check available_outputs before each installation. Never install components with missing prerequisites. Submit only when all requested outputs (including export_ready) are available in available_outputs. Prioritize components directly related to the target output (e.g., `preview_ready` requires `layout_ready` and `text_ready`). Avoid irrelevant components like `font_ready` or `glyph_ready` when `print_ready` is the target. Always inspect before installing critical components (e.g., Export, PDF) to verify prerequisites (e.g., layout, text). Submit immediately upon achieving the required output to prevent dependency conflicts and irreversible image voidance.


## New Section

## Installation Workflow
- Always inspect available_outputs and starting_stock before installing any component
- Verify all required prerequisites are installed using `inspect`
- Reinspect after each installation to confirm state
- Only proceed to install if all dependencies are satisfied
- Submit only when all requested outputs are ready