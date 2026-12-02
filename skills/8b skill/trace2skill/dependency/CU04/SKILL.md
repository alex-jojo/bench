---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.



## New Section

## Workflow Guidelines
- Install components in prerequisite order to maintain dependency integrity.
- Prioritize installations that expand `available_outputs` (e.g., `runtime_ready`, `glyph_ready`).
- Submit only after verifying all required outputs (e.g., `text_ready`, `export_ready`) are present.
- Parallelize independent components (e.g., `install_print`, `install_preview`) when dependencies are satisfied.
## New Section

## Dependency Verification Checklist
- Confirm `available_outputs` and `starting_stock` match prerequisite requirements.
- Reinspect after each installation to track progress.
- Reserve 2 work units for error recovery.
- Validate outputs progressively: Runtime → Glyph → Font → Text → Layout.
- Use `episode_completed_operations` to infer missing prerequisites from historical data.
## Critical Workflow
1. **Inspect First**: Use `inspect` to verify `available_outputs`, `starting_stock`, and remaining work units before installation. Confirm all dependencies are met to avoid irreversible image voids.
2. **Dependency Prioritization**: Install foundational components (Runtime, Glyph, Font) before target outputs (Text, Layout, Export). Follow order: Runtime → Glyph → Font → Text → Layout.
3. **Resource Efficiency**: Use one work unit per installation; reserve at least 2 units for error recovery. Reuse completed outputs instead of reinstalling.
4. **Sequential Validation**: After each installation, inspect `available_outputs` to confirm readiness. Submit only when all requested outputs (e.g., `text_ready`, `export_ready`) are explicitly available.

## Failure Prevention
- **Do not** install components beyond required outputs.
- **Always** validate prerequisites using `episode_completed_operations` and `starting_stock`.
- **Parallelize Independently**: Reorder installations of independent components (e.g., Runtime, Glyph, Screen) when dependencies are satisfied.
- **Submit Immediately**: Use `submit_installation` as soon as required outputs are achieved to avoid unnecessary actions.

## Validation Checklists
1. Before installing: Verify prerequisites via `inspect` and confirm work unit availability.
2. After installation: Validate output readiness (e.g., `font_ready`, `layout_ready`).
3. Before submitting: Ensure all required outputs are present and dependencies are satisfied.
