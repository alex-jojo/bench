# Complete skill directory

## File SKILL.md

---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

[reference: workflow-patterns](references/workflow-patterns.md) for detailed dependency sequences and validation protocols



## Learning objective

## Workflow Guidelines

1. **Dependency Order**: Install components in this sequence: `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` → `layout_ready` → `export_ready`. This avoids prerequisite conflicts and ensures proper interdependence.
2. **Inspection Check**: Use `inspect` before installing new components to validate `available_outputs` and remaining work units (max 11).
3. **Submission Criteria**: Only submit when all required outputs are explicitly confirmed ready.

⚠ **Do not** install components without verifying their prerequisites are already available in `available_outputs`.

### Resource Management
After each installation, execute `inspect` to track work units and available outputs. This prevents resource exhaustion and ensures efficient allocation.

### Output Prioritization
Focus on required output paths (e.g., `pdf_ready`) while installing necessary intermediates. Reuse completed outputs as prerequisites to minimize resource consumption.
## New Section

## Critical workflow
1. Begin with `inspect` to confirm starting_stock and target outputs
2. Apply dependency order from success_memory patterns
3. Use `submit_installation` only after all required outputs are in `available_outputs`

Components requiring prerequisites:
- Screen: Must have `layout_ready` and `text_ready`
- Export: Requires `raster_ready` or `pdf_ready`
- Preview: Depends on `layout_ready` and `text_ready`

Always validate these dependencies with `inspect` before installation.
## Critical Workflow Steps
- **Inspect Prerequisites**: Use `inspect` to confirm all dependencies (e.g., Layout for Export) are in `available_outputs` before installing.
- **Install Only Required Components**: Focus on the target output and its direct dependencies. Avoid non-critical components like `install_font` or `install_glyph` unless explicitly needed.
- **Verify Before Submission**: Confirm the required output (e.g., `export_ready`) is in `available_outputs` before calling `submit_installation`.
- **Stop Early**: Cease installations once the required output is achieved to prevent redundant work.
- **Check Dependencies**: Validate prerequisites using `starting_stock` and `available_outputs` before installation.
- **Prioritize Target Components**: Always prioritize components directly required for the target output (e.g., `pdf_ready`).
- **Regular Inspection**: Use `inspect` frequently to track progress and ensure no critical prerequisites are missed.

## Workflow Best Practices
- **Prerequisite First**: Install foundational components (e.g., Runtime) before dependent ones (e.g., Glyph, Font)
- **Validate Sequentially**: Confirm new outputs are available after each installation
- **Plan Resource Use**: Sequence installations to minimize work unit consumption and retries
- **Dependency Chain**: Always verify `available_outputs` matches target requirements before installing

## Submission Strategy
Submit only after completing all required components to avoid redundant calls.


## File references/workflow-patterns.md

## Dependency Installation Patterns

### Prerequisite Ordering
Install components in dependency order: `Runtime` → `Glyph/Font` → `Text`. This prevents invalid installations and preserves work units.

### Validation Protocol
After each install, check `available_outputs` contains expected components before proceeding.

### Resource Optimization
Use `inspect` to plan installation sequence, avoiding retries and ensuring all prerequisites are met before final submission.

