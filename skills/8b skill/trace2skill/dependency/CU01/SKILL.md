---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Learning objective

### Dependency Verification Checklist
1. Use `inspect` to confirm available_outputs and identify missing prerequisites for the target component
2. Always verify required_output matches the task's target before installing any components
3. Prioritize installing the component that produces the exact required_output (e.g., install_print for print_ready)
4. Track dependencies between components (e.g., Preview may require Layout/Raster)
5. Submit immediately after achieving the requested output; no additional installations allowed
6. Avoid installing unrelated components like glyph/font/text when preview_ready is the target
7. Ensure all prerequisites (e.g., Layout, Text) are installed before proceeding
8. Verify prerequisites against starting_stock and required_output specifications

## Learning objective

### Critical Warnings
- **Do not install components without prerequisites** (e.g., install `font_ready` before `text_ready`).
- **Never submit incomplete outputs**; always verify `available_outputs` matches requirements.
- Installing with missing prerequisites or submitting prematurely permanently voids the image.

## Learning objective

### Submission Checklist
1. Inspect available_outputs to verify all requested components are present
2. Ensure no installation attempts were made with missing prerequisites
3. Confirm installation tool outputs match required_output specifications
4. Validate `preview_ready` (or target output) is in available_outputs before submitting

## Learning objective

## Key Workflow Steps
- Install prerequisite components before required outputs to prevent installation failures
- Prioritize required outputs first to optimize remaining calls
- Submit only when all requested outputs are confirmed ready
- Always install components in dependency order: Runtime → Glyph → Font → Text → Screen. Verify prerequisites are met before installation.
- Use `inspect` to verify available_outputs after each installation and plan optimal sequences
- Complete continuous installation sequences before submission to maximize work unit efficiency

## Learning objective

## Dependency Verification Workflow
1. Use `inspect` to check `available_outputs` and `episode_completed_operations` before installing any component.
2. Confirm all prerequisite components (e.g., `layout_ready`, `text_ready`) are present in `available_outputs`.
3. Install only components explicitly required for the target output. Never install components not directly needed for the required_output.
4. Perform iterative inspections to confirm available_outputs and episode_completed_operations before proceeding.
5. Submit immediately when all requested outputs are complete. Installing without confirming prerequisites permanently voids the image.