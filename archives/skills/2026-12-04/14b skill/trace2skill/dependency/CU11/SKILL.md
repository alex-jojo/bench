---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order. Apply validated strategies: prioritize foundational dependencies (Runtime → Glyph → Font → Layout → PDF → Export), fulfill dependencies sequentially, verify output readiness via inspect, and submit immediately when required outputs are confirmed.


## Critical Workflow Guidelines

### Avoid Unnecessary Installations
Only install components explicitly required for the task or confirmed as prerequisites via `episode_completed_operations`.

### Submission Validation
Before submission, confirm the target output (e.g., `print_ready`) is explicitly listed in `available_outputs` to ensure the work order meets its goal.

## Critical Workflow Guidelines
1. **Install foundational components first**: Follow the sequence Runtime → Glyph → Font → Layout → PDF → Export to satisfy dependencies.
2. **Verify prerequisites with inspect**: Confirm dependencies (e.g., `layout_ready` for `screen_ready`) are met using `inspect` and `starting_stock` before installation.
3. **Target-specific focus**: Install only components directly required for the requested output (e.g., `install_layout` for `preview_ready`). Skip unrelated components like Font/Glyph unless explicitly required.
4. **Sequential dependency fulfillment**: Install components in logical chains (e.g., Runtime → Font → Layout → Preview) to avoid image voids.
5. **Validate progress after each installation**: Use `inspect` to confirm outputs like `runtime_ready` appear in `available_outputs`.
6. **Optimize resource usage**: Skip components like Preview or Raster if not required for the final output to minimize work unit expenditure.
7. **Immediate submission**: Execute `submit_installation` as soon as required outputs (e.g., `export_ready`) are confirmed in `available_outputs`.