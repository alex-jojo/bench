---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Dependency Installation Order
Install foundational components first (Runtime → Glyph → Font → Text → Layout → PDF → Export). Verify prerequisites are complete before installing dependent components.

## Installation Prioritization
- Focus exclusively on components required by the requested output (e.g., `raster_ready`) and ignore unrelated components unless dependencies are explicitly verified
- Install only components directly required for the target output (e.g., `text_ready`) to conserve work units
- Use `inspect` to determine correct installation order, ensuring prerequisites are satisfied before proceeding
- Prioritize using outputs from starting_stock before installing new components


## Verification Process
1. Use `inspect` to identify available_outputs and episode_completed_operations
2. Validate dependencies through inspection before installation (e.g., `preview_ready` requires `layout_ready` or `raster_ready`)
3. Confirm prerequisites via inspection to avoid irreversible image voiding
4. After each installation, inspect available_outputs to confirm incremental progress (e.g., runtime_ready → glyph_ready → font_ready)

- **Prerequisite Validation Checkpoints**:
  - [ ] Confirm available_outputs contains all required prerequisites
  - [ ] Verify no missing_processing_prerequisite errors in inspection results
  - [ ] Cross-reference component requirements with available_outputs
  - [ ] Install dependencies first if any are missing


## Workflow Optimization

### Resource Efficiency
Install only components explicitly required for the target output. Avoid extraneous components unless mandated by dependencies.

### Immediate Submission
Trigger `submit_installation` as soon as required outputs are confirmed in available_outputs to minimize resource usage.

### Prerequisite Chain Identification
Identify dependencies using chains (e.g., `pdf_ready` requires Runtime, Glyph, Font, Text, Layout). Always satisfy prerequisites before installing dependent components.