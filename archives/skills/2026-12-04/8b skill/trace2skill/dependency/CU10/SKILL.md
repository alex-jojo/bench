# Complete skill directory

## File SKILL.md

---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Critical Workflow Steps
1. **Verify prerequisites**: Use `inspect` to confirm all dependencies are available before installing any component.
2. **Install minimally**: Only install components required for the target output (e.g., `glyph_ready`, `raster_ready`). Avoid unrelated components like Font, Layout, or Preview unless explicitly needed.
3. **Prioritize critical path**: Address core requirements first (e.g., Glyph, Text, Raster) to maintain focus and reduce error risk.
4. **Validate chain**: Ensure full dependency chain (e.g., Layout/Text for PDF) is met before final installations.
5. **Submit immediately**: When all required outputs are ready, use `submit_installation` to finalize.

## Key Strategies
- Install components in dependency order: Runtime → Glyph → Font → Text → Raster → Print → Export
- Always verify `available_outputs` and `starting_stock` before installation
- Use `inspect` after each installation to track progress
- Avoid redundancies: Skip non-essential components (e.g., Font/Raster) to preserve work units
- Submit only when exact target output (e.g., `pdf_ready`, `print_ready`) is present in available_outputs


## Dependency Verification Workflow

Use the `inspect` tool to:
1. Check starting_stock and available_outputs
2. Identify required dependencies for target outputs
3. Install only missing components in dependency order
4. Validate outputs before proceeding

Refer to [references/dependency-checking.md](references/dependency-checking.md) for detailed examples.

## Key Workflow Patterns

- Always verify starting_stock and target outputs before installation
- Prioritize foundational components (e.g., runtime, text) first
- Confirm all requested outputs are present before submitting_installation
- Use `inspect` after each installation to track available_outputs
- Submit immediately when all requested outputs are ready

- [Workflow Patterns](references/workflow-patterns.md)

## File references/dependency-checking.md

## Dependency Checking Examples

### Preview Component
To install `preview_ready`:
1. Inspect for `export_ready`, `layout_ready`, and `text_ready`
2. Install missing components in this order
3. Confirm all prerequisites are available before proceeding

### General Pattern
Always verify:
- Starting stock components
- Target output dependencies
- Available_outputs before installation

Use `inspect` after each installation to track progress.

## File references/workflow-patterns.md

## Workflow Patterns

### Minimal Installation
- Always start with `inspect` to confirm available_outputs
- Cross-reference required_output with starting_stock
- Install components in dependency order, stopping when required_output is complete
- Submit immediately after final required component is installed

### Dependency Verification
1. Check `available_outputs` and `starting_stock` before installation.
2. Avoid installing components with unmet dependencies (e.g., `preview_ready` without `raster_ready`).

### Critical Path Priority
Install components that directly contribute to the required output first. Non-essential components (e.g., `font_ready`, `print_ready`) should be deferred or omitted.

### Common Pitfalls
- Installing components not in required_output
- Delaying submission after completing required_output
- Reinstalling components already in starting_stock

