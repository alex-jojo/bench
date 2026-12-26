---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Dependency Verification and Inspection Protocol
- Always inspect available_outputs and remaining resources before installing components with prerequisites
- After each installation, use `inspect` to confirm progress toward required outputs
- For critical components like export_ready, verify layout_ready/text_ready exist before installation

## Workflow Guidelines

- **Check required_output first**: Identify target output (e.g., "font_ready") and its direct dependencies from starting_stock.
- **Install only needed components**: Use `inspect` to confirm available_outputs before installing. Never install components unrelated to the target.
- **Submit immediately**: Once required_output is ready, use `submit_installation` immediately. Continuing installation after submission causes irreversible failures.
- **Verify prerequisites**: Ensure all dependencies are present in available_outputs before installing a component.

Use `inspect` after each action to track progress and avoid redundant steps.

Validate component dependencies strictly: PDF requires Raster, Layout needs Text, and Preview depends on Export. Dependencies are not implicit; validate requirements from task rules or observations before installation.

## Installation Sequence
Install components in this exact order: runtime → glyph → font → text → layout → raster → pdf → export → screen → preview. Each component depends on the previous output in available_outputs. Verify all required outputs are present before submitting.

## Validation Requirements
- Always check available_outputs before installing
- Do not install components that are already present
- Confirm each installation produces its named output (e.g., install_runtime produces runtime_ready)
- Maintain ≥3 work units remaining before installation
- Submit only when all requested outputs match the target configuration
