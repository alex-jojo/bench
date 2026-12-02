name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Core rules
1. Install components in dependency order defined by successful traces (e.g., runtime → glyph → font → text → layout for layout_ready)
2. Verify explicit requirement for each component before installation
3. Reuse available_outputs to avoid redundant installations
4. Submit only when all requested outputs are ready and no irreversible failures occurred

### Guardrails
- Do not install components not explicitly required for the requested output
- Inspect all prerequisites for Preview and Screen before installation
- Validate dependencies for layout_ready (runtime, glyph, font, text)
- Avoid assuming independence for components with hidden dependencies