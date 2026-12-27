---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Installation Sequence
Install components in this order: runtime_ready → glyph_ready → font_ready → text_ready → layout_ready → pdf_ready → export_ready. Always verify prerequisites with `inspect` before each installation. Use exactly 6 work units across these steps and submit only when all required outputs are confirmed in available_outputs.

### Dependency Rules
- Runtime must be installed before Glyph
- Glyph must be installed before Font
- Font must be installed before Text
- Text must be installed before Layout
- Layout must be installed before PDF
- PDF must be installed before Export
- Use `inspect` to verify component readiness before each installation

### Workflow Steps
1. Inspect starting_stock and required_output using `inspect`
2. Install Runtime first
3. Install Glyph after Runtime is ready
4. Install Font after Glyph is ready
5. Install Text after Font is ready
6. Install Layout after Text is ready
7. Install PDF after Layout is ready
8. Install Export after PDF is ready
9. Submit only when all requested outputs are confirmed in available_outputs

**Validation Checkpoints**
- Always validate prerequisites using `inspect` before installing components
- Check available_outputs for pre-installed components like runtime_ready
- Prioritize required outputs (e.g., pdf_ready) by verifying dependencies first
- Avoid redundant installations by reusing pre-installed components from starting_stock

### Submission Validation
Submit_installation only when screen_ready and preview_ready are confirmed in available_outputs. Ensure all requested outputs are explicitly needed for the target output (e.g., export_ready requires runtime_ready and layout_ready). DO NOT install components not listed in required_output.
