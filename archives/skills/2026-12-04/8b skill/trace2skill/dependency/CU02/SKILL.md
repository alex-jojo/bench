# Complete skill directory

## File SKILL.md

---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
See [references/workflow-patterns.md](references/workflow-patterns.md) for detailed dependency chains and resource management strategies
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Verify starting_stock and required_output before installation. Install components in this fixed sequence: text_ready → font_ready → layout_ready → export_ready. Submit only after preview_ready is achieved. Check prerequisites explicitly when dependencies are defined in the task.

Before installing any component:
1. Inspect available_outputs to confirm all prerequisites are present
2. Validate dependencies against required_output specifications
3. Install components in prerequisite order (e.g., Text → Layout → Export)
4. Only install components explicitly needed for the target output
5. Use `inspect` to verify available_outputs and remaining resources
6. Submit immediately after completing required outputs (e.g., font_ready)

Failure to follow this sequence will permanently void the work image. For complex dependencies, refer to [workflow-patterns.md](references/workflow-patterns.md).


## New Section

## Critical workflow
1. Read starting_stock and required_output
2. Install only missing components needed for required_output
3. Use fixed installation sequence when dependencies are implicit
4. Submit immediately after final component (preview_ready) is installed
5. Verify all outputs are ready before submission

Install foundational components (Runtime, Glyph, Font, Text, Layout) before dependent ones (Screen, Preview, Export). Verify all required outputs are in available_outputs before submitting. Always check prerequisites before installation to avoid irreversible failures.

## File references/workflow-patterns.md

## Dependency Installation Patterns

### Prerequisite Chain
Install foundational components first:
1. Runtime → Glyph → Font → Text
2. Raster → Layout → Preview

### Resource Management
Install one component per work unit:
- Use `inspect` after each installation
- Track `episode_completed_operations` for audit

### Submission Validation
Always confirm:
- All required outputs are in available_outputs
- No missing prerequisites
- Work units remain sufficient for final submission

### Required Output Focus
Only install components explicitly needed for the target output (e.g., `layout_ready`). Non-essential components like `raster` or `preview` should never be installed unless required by the task.

### Prerequisite Checks
Before installing any component, confirm all prerequisites are available in `available_outputs`. For example, `preview_ready` requires `layout_ready` and `text_ready` to be present.

### Work Unit Optimization
Track work unit consumption: install only what's necessary to leave resources for troubleshooting. If an installation voids the image, no recovery is possible.

