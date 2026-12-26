---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


### Workflow
1. Install components in the order: runtime → glyph → font → text → layout
2. Use `inspect` after each installation to verify output availability
3. Reuse already installed components when possible
4. Submit only when all required outputs (export_ready, layout_ready, etc.) are confirmed available

### Validation
- Check that no installation attempts are made on missing prerequisites
- Verify that all requested outputs are present in available_outputs before submission

### Warnings
- Avoid installing redundant components
- Do not submit before all required outputs are explicitly confirmed as ready


### Pre-Installation Checklist
- Before installing any component, use the `inspect` tool to verify all prerequisites are met.
- Do not attempt to install components that are already in the `available_outputs` list.
- For critical components (e.g., `print_ready`), ensure all dependencies are confirmed via `inspect` before installation.

### Installation Guidelines
Install only components directly required for the target output. Check the required_output and install missing components. Do not install unrelated components.
