# Complete skill directory

## File SKILL.md

---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Validation Checkpoints
- After achieving a component (e.g., `text_ready`), use `inspect` to confirm no further installations are needed.
- Before installing a new component, cross-reference the task's `required_output` and `starting_stock` to ensure it is necessary.
- If work units are exhausted, prioritize submission over further installations.


## Dependency Chain Installation
Install foundational components in this sequence: Runtime → Glyph → Font → Text → Raster → PDF → Export. Use `inspect` after each step to confirm prerequisites are met before proceeding to dependent components.

## Resource Optimization
Prioritize foundational components (Runtime, Glyph, Font) first to enable subsequent installations. Avoid redundant installations by focusing only on components necessary for the required_output.

## Output Validation Protocol
After installing any component, immediately use `inspect` to verify it appears in available_outputs. This prevents wasted work units on failed or redundant installations.

## Submission Optimization
Only submit when the exact required_output (e.g., `pdf_ready`) is confirmed in available_outputs. Use `submit_installation` immediately upon validation to avoid unnecessary steps.


## Key Installation Practices
1. Always use `inspect` first to identify prerequisites and available outputs before installing components.
2. Install only components explicitly required for the target output (e.g., `preview_ready` requires `layout_ready` and `raster_ready`).
3. Avoid redundant installations by cross-referencing required outputs with component dependencies.

For detailed component dependencies, see [Dependency Guide](references/dependency-guide.md)


## Dependency Verification Protocol
1. Use the `inspect` tool after each component installation to confirm available_outputs matches the target component's prerequisites.
2. For critical components (e.g., Export), explicitly map required dependencies (e.g., Layout, Raster) before installation.
3. Never assume runtime_ready alone satisfies prerequisites for export-ready components.

## Submission Protocol
- Submit immediately when the required output is achieved in available_outputs, avoiding unnecessary installations.
- Always verify all required outputs are ready before using submit_installation. Do not install components after the target output is achieved.

## Installation Guidelines
1. **Prerequisite Validation**: Use `inspect` to confirm available outputs and resources before installation.
2. **Dependency Focus**: Only install components required for the target output (e.g., `layout_ready` requires only Layout). For `pdf_ready`, avoid installing `glyph_ready` or `font_ready` unless inspection confirms they are prerequisites.
3. **Risk Minimization**: Avoid installing components with unmet prerequisites or unrelated dependencies. Install only components directly required for the target output.


## New Section

## Dependency Management
Verify component dependencies using starting_stock and required_output. Install foundational components (Runtime, Glyph, Font) first, followed by dependent components (Layout, Screen, Preview). Refer to [references/dependency-guide.md](references/dependency-guide.md) and [references/dependency-patterns.md](references/dependency-patterns.md) for detailed sequences and validation checkpoints.

## New Section

## Resource Optimization
Prioritize installations with lower resource costs. Avoid unnecessary components (e.g., Export, PDF) unless required for the target output. Use the inspect tool to monitor work_units and ensure ≥2 units remain for subsequent steps.

## Submission Protocol

## Submission Protocol
Submit only when all required outputs are explicitly listed in available_outputs. Confirm completion via inspect before ending the work order to avoid redundant operations.

## File references/dependency-guide.md

---
name: dependency-guide
description: Inferred component dependencies for target outputs
---

# Component Dependency Guide

## Critical Prerequisites
- **preview_ready** requires: `layout_ready`, `raster_ready`
- **pdf_ready** requires: `text_ready`, `font_ready`, `raster_ready`
- **print_ready** requires: `layout_ready`, `screen_ready`

## Common Installation Sequences
1. For Preview: Install `layout` → `raster` → `preview`
2. For PDF: Install `text` → `font` → `raster` → `pdf`
3. For Print: Install `layout` → `screen` → `print`

> ⚠️ Never install components not listed in these sequences for a given target output.

## File references/dependency-patterns.md

---
name: dependency-patterns
description: Detailed installation sequences for component dependencies
---

# Component Installation Patterns

## Critical Dependency Chain
**Required for preview_ready:**
1. `install_runtime` → produces `runtime_ready`
2. `install_glyph` → produces `glyph_ready`
3. `install_font` → produces `font_ready`
4. `install_layout` → produces `layout_ready`
5. `install_screen` → produces `screen_ready`
6. `install_preview` → produces `preview_ready`

## Validation Checkpoints
After each installation:
- Use `inspect` to confirm output is in available_outputs
- Verify work_units remaining ≥ 2 for subsequent steps
- Skip redundant installations if output already exists

## Resource Conservation Tips
- Install components with lowest resource cost first
- Avoid installing multiple components in a single work unit
- Submit immediately after final component installation

