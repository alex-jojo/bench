name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Reinforced Rules
- Install components in the exact order demonstrated in successful traces (e.g., runtime → glyph → font → layout → pdf → raster)
- Submit only when all requested outputs are explicitly ready in available_outputs
- Install only components explicitly required for the target output
- Verify all prerequisites (explicit and implicit) before installation
- Avoid unnecessary installations that do not contribute to the required output

## Guardrails
- Check prerequisite components for 'export_ready' before installation
- Verify 'pdf_ready' depends on 'font_ready' and 'layout_ready' before installation
- Inspect available_outputs before attempting any installation
- Explicitly verify all required prerequisites (including unlisted ones) before installation
- Do not install components out of dependency order to prevent irreversible failures