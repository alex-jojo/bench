# Complete skill directory

## File SKILL.md

---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
## Learning objective
Infer component dependency chains from work-order histories. Install prerequisites in logical sequence, verify outputs incrementally, and submit immediately when required outputs are ready.

## Installation Guidelines
1. **Pre-Installation Inspection**: Always use the `inspect` tool to verify component dependencies, available resources, and completed operations before installation.
2. **Dependency Priority**: For target components with known prerequisites (e.g., Screen → Layout/Raster), explicitly install missing prerequisites first using `inspect` to confirm readiness.
3. **Targeted Installation**: Install only components directly required for the final output (e.g., `preview_ready` requires `raster_ready` and `layout_ready`). Avoid installing unrelated components like Font or Glyph unless explicitly required.
4. **Resource Awareness**: Check `starting_stock` and `episode_completed_operations` to avoid redundant work and wasted work units.
5. **Immediate Submission**: Submit as soon as all requested outputs are confirmed ready via inspection.

## Validation Checkpoints
- ✅ Use `inspect` at decision points to validate state and dependencies
- ✅ Submit only when all requested outputs are confirmed ready
- ✅ Reuse existing outputs in `starting_stock` before installing new components
- ⚠️ Do not install components with unmet prerequisites (risk voiding the image)
- ⚠️ Do not install components unrelated to the required output


## Prerequisite Validation
Before installing any component:
1. Use `inspect` to confirm all required dependencies are present in `available_outputs`
2. Check `episode_completed_operations` for prior installations
3. Consult [references/dependency-checks.md](references/dependency-checks.md) for component-specific prerequisite requirements

## Resource Efficiency
Install only components explicitly required for the target output. Use `inspect` to verify `available_outputs` and avoid wasting work units on extraneous installations.

## Verification Before Submission
Only call `submit_installation` when the required output is explicitly listed in `available_outputs`. Confirm completion through inspection before finalizing the work order.


See [Dependency Patterns](references/dependency-patterns.md) for detailed installation ordering rules.


## File references/dependency-checks.md

---
name: dependency-checks
description: Component prerequisite relationships for installation validation
---

# Component Prerequisite Reference

Before installing any component, verify its dependencies are met:

| Component       | Required Prerequisites               |
|----------------|--------------------------------------|
| Raster         | runtime_ready, font_ready, glyph_ready |
| Layout         | text_ready, font_ready               |
| Preview        | raster_ready, layout_ready           |
| Print          | layout_ready, runtime_ready          |
| PDF            | raster_ready, text_ready             |
| Screen         | runtime_ready, font_ready            |
| Export         | layout_ready, raster_ready           |

**Action Rule**: If any prerequisite is missing, installation will fail. Always check this table before attempting installation.

## File references/dependency-patterns.md

---
name: dependency-patterns
description: Common component dependency chains for installation ordering
---

# Component Dependency Patterns

## Critical Dependency Chains
| Target Component | Required Prerequisites |
|-------------------|------------------------|
| `pdf_ready`       | `glyph_ready`, `font_ready`, `layout_ready` |
| `preview_ready`   | `raster_ready`, `text_ready` |
| `print_ready`     | `layout_ready`, `font_ready` |

## Installation Order Rules
1. Always inspect first to confirm prerequisites
2. Install prerequisites in reverse dependency order (e.g., install `glyph` before `pdf`)
3. Never install components not explicitly required for the target output
4. Use inspection results to validate completion before proceeding

## Example Workflow
1. Inspect to confirm target dependencies
2. Install missing prerequisites in correct order
3. Verify all prerequisites are ready
4. Install target component
5. Submit when all required outputs are ready

