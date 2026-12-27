---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Follow this sequence: install runtime first, then glyph, font, text, layout, preview, print, and export last. After each installation, verify available_outputs contains the produced component. Before installing any component, inspect available_outputs to confirm prerequisites are installed. Submit only when all requested outputs (e.g., preview_ready) are confirmed ready in available_outputs.

1. Always use `inspect` to verify available_outputs and prerequisites before installing any component.
2. Follow the correct installation order: runtime → glyph → font → text → layout → preview → print → export.
3. Submit only when all required outputs are ready (check `available_outputs` before submission).

### Installation Order Checklist
- Install runtime before glyph
- Install glyph before font
- Install font before text
- Install text before layout
- Install layout before preview
- Install preview before print
- Install print before export

### Workflow Steps
1. Inspect available_outputs and remaining resources
2. Install required_output first using its specific tool
3. Check tool descriptions for implicit dependencies
4. Avoid reinstalling already ready components
5. Submit only when all requested outputs are confirmed ready via `inspect`
