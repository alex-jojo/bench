name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Rules
- Install components in the order: runtime → glyph → font → text → raster → screen
- Submit only when all requested outputs are explicitly ready and no irreversible actions have been taken
- Only install components explicitly required for the requested outputs
- Verify all prerequisites are available in available_outputs before installation
- install_screen requires layout_ready or pdf_ready to be installed first