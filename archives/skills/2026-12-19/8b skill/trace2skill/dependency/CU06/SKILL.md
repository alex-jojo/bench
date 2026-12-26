---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Critical Installation Workflow
1. **Prerequisite Validation**: Use `inspect` to confirm all dependencies (e.g., `layout_ready`, `text_ready`, `font_ready`) are in `available_outputs` before installing any component. Failures here are irreversible.
2. **Core Component Prioritization**: Install foundational components (`install_layout`, `install_text`, `install_font`) before dependent components. Validate dependency chains via `inspect` for components with subcomponents.
3. **Target-Only Installation**: Focus exclusively on components required for `required_output` (e.g., `glyph_ready`). Avoid unrelated components like `print_ready` or `export_ready` unless explicitly needed.
4. **Resource Optimization**: Use `starting_stock` and target to create a dependency checklist. Install only missing components needed for `required_output` in optimal order.
5. **Immediate Submission**: Once the required output is achieved, submit immediately to prevent irreparable errors from unnecessary installations.


## Workflow

1. Install prerequisite components identified through dependency analysis
2. Verify "available_outputs" after each installation
3. Only submit when all requested outputs are present

⚠️ **Do not install components without verifying their prerequisites are in available_outputs**

### Installation Order
- Always install foundational components (Runtime, Glyph) first, followed by text-related components (Font, Text)
- Prioritize components with higher resource demands to optimize work unit usage
- Install only components required for the target output

### Submission Validation
- Confirm all requested outputs (e.g., `screen_ready`, `preview_ready`) are explicitly listed in `available_outputs` before calling `submit_installation`