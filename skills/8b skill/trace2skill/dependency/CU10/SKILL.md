---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Critical Workflow Steps
1. **Verify prerequisites**: Use `inspect` to confirm all dependencies are in `available_outputs` before installation
2. **Prioritize required outputs**: Install only components explicitly needed for the target output (e.g., `pdf_ready` requires `layout_ready` but not `font` or `glyph`)
3. **Install in dependency order**: Follow component dependencies (e.g., font → text → layout → pdf)
4. **Submit immediately**: Use `submit_installation` as soon as all requested outputs are ready

### Prerequisite Checklist
- Always inspect `available_outputs` before installation
- Confirm components are required by the task target
- Never install components beyond the required output
- Validate state after each installation using `inspect`

Infer dependencies from starting_stock and required_output. Install components in prerequisite order, verify available_outputs after each installation, and submit only when all requested outputs are explicitly achieved. Always install foundational components (runtime, glyph, font) before critical outputs like layout_ready. Prerequisites must be fully resolved before installing dependent components. Use `inspect` after every installation to validate outputs like `export_ready`, `font_ready`, or `layout_ready` before proceeding. Submit only when `pdf_ready` appears in available_outputs. Prioritize one-component installations to conserve work units. Never install components without confirming prerequisites are complete.



## New Section

## Dependency Verification Workflow
1. Before installing any component, use `inspect` to confirm `available_outputs` contains all prerequisites
2. Install components in dependency order (e.g., font → text → layout → pdf)
3. After each installation, run `inspect` to validate current state
4. Only proceed when all required outputs are present in `available_outputs`
## Learning objective

## Key Practices
- **Dependency Order**: Install components only after prerequisites are satisfied (e.g., install_runtime before install_glyph).
- **Progressive Verification**: Use `inspect` after each installation to confirm `available_outputs`.
- **Submission Criterion**: Wait for all required outputs (e.g., `pdf_ready`) before calling `submit_installation`.