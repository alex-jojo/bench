---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Learning objective

## Installation Workflow
1. Check starting_stock and required_output
2. Install dependencies in verified order (runtime → glyph → font → text → layout → pdf → export)
3. Confirm available_outputs incrementally after each installation
4. Use inspect to validate state before submitting_installation

## New Section

## Validation Checklist
- [ ] Starting stock matches task description
- [ ] All dependencies installed before target
- [ ] No missing prerequisites in available_outputs
- [ ] Required output is last to complete
- [ ] Work units and calls sufficient for installation attempts
## Critical Workflow Steps
- **Always inspect** available_outputs and prerequisites before installing any component
- **Verify dependencies** (e.g., PDF requires layout_ready, text_ready, and raster_ready) using starting_stock and completed_operations
- **Prioritize target-related components** (e.g., export_ready requires install_export, which may depend on install_text)
- **Avoid installing unrelated components** like install_glyph or install_screen unless explicitly needed for required_output
- **Submit immediately** when all requested outputs are complete to avoid resource depletion
- **Reorder installations** if dependencies are missing, using 'inspect' to validate availability before each attempt
- **Critical Check**: If font_ready or any required output is achieved, prioritize submission over non-essential installations

Before installing any component:
1. Use `inspect` to verify all prerequisites are in `available_outputs`
2. Confirm the component is directly required for the target output
3. Install components in dependency order, confirming each prerequisite is ready before proceeding
4. Regularly check resource status with `inspect` to avoid irreversible errors

Install components in this order: runtime → glyph → font → text → layout → pdf → export. Check remaining work units (minimum 1) before each installation. Use 'inspect' after each step to validate available_outputs. Never install components already in available_outputs. Submit only when all requested outputs are present and no work units remain.
