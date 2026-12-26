# Complete skill directory

## File SKILL.md

---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Before installing components: 1. Use `inspect` to verify prerequisites from available_outputs and episode_completed_operations 2. Prioritize required outputs (e.g., raster_ready, print_ready) over optional components 3. Follow dependency chains from starting_stock to required_output 4. Install only components explicitly needed for the target 5. Use `submit_installation` only when all requested outputs are ready

For complex dependencies: See [dependency-patterns.md](references/dependency-patterns.md) and [installation-order.md](references/installation-order.md)

Always install components directly required by the target output (`export_ready`). Respect implicit dependencies by installing in sequences that satisfy prerequisites (e.g., `glyph_ready` → `text_ready` → `export_ready`). Verify available_outputs after each installation and confirm all requested outputs are explicitly produced before submission.


## Learning objective

## Key Workflows

- **Targeted Installation**: Install only components producing required outputs (e.g., `install_raster` for `raster_ready`).
- **Validation Check**: Inspect available_outputs before submission to ensure all requested outputs are present.
- **Short Sequence**: Avoid unrelated installations to maintain image integrity.

## Dependency Chain Management
Identify prerequisite relationships. Install runtime, glyph, and font components before text to establish foundational dependencies.

## Installation Order Optimization
Reorder installations strategically when dependencies are satisfied to minimize work unit usage. Prioritize components with no prerequisites first.

## Progressive Output Verification
After each installation, inspect available_outputs to confirm success. Proceed only when all prerequisites for the next component are satisfied.

## Submission Validation
Confirm all required outputs (e.g., `text_ready`) are explicitly listed in available_outputs before submission. Never submit until complete compliance is verified.

## File references/dependency-patterns.md

## Dependency Management Patterns

1. **Prerequisite Check**: Always call `inspect` before installation to validate available_outputs
2. **Installation Order**: Follow dependency chain from starting_stock to required_output
3. **Critical Path**: Install components in sequence that satisfies target output's dependencies

Example: Text → Font → Glyph → Preview

## File references/installation-order.md

## Installation Order Patterns
1. Always install components from starting_stock first
2. Resolve dependencies in order: [raster → text → layout → pdf]
3. Use `inspect` after each installation to confirm outputs
4. Never install components not explicitly required by the target

