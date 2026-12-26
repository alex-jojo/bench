---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Dependency Verification
Always inspect available_outputs and confirm all required components for a target output are present before installation. Use the `inspect` tool to validate prerequisites like layout_ready and text_ready before installing pdf_ready. Do not install components without verifying their dependencies.

### Component Prioritization
Install only components directly required for the target output (e.g., `glyph_ready`). Avoid installing non-essential components like Raster, Font, or Preview unless explicitly needed. Track remaining work units to optimize resource use.

### Installation Order
Install components in dependency-satisfying order. For example, install layout_ready and text_ready before pdf_ready. Use the `inspect` tool to identify missing prerequisites and install them first.

### Submission Protocol
1. Confirm required_output is achievable with starting_stock
2. Install only missing components in dependency order
3. Submit_installation immediately after completing the requested outputs
4. Perform final inspection to ensure no prerequisites are missing


## New Section

## Key Workflow Patterns

- **Dependency Prioritization**: Install prerequisite components (e.g., `font_ready` → `glyph_ready` → `runtime_ready` → `text_ready`) before dependent components to fulfill dependencies and avoid irreversible failures.
- **Sequential Installation**: Follow a balanced sequence that minimizes redundant steps, conserves work units, and builds on previously installed components (e.g., `export_ready` requires `text_ready` and `layout_ready`).
- **Validation Protocol**: Confirm all required outputs (e.g., `preview_ready`, `screen_ready`) are explicitly available in `available_outputs` before submitting. Use `inspect` after each installation step.
- **Resource Management**: Avoid installing unused components (e.g., `print_ready`, `raster_ready`) and prioritize components that directly contribute to the target output.
- **Final Verification**: Submit only when all requested outputs are confirmed ready. Use `inspect` to ensure no prerequisites are missing.