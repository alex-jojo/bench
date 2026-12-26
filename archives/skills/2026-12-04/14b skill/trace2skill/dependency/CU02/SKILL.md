# Complete skill directory

## File SKILL.md

---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Workflow Steps

1. **Inspect First**: Use `inspect` to identify available outputs, dependencies, and required prerequisites.
2. **Prioritize Dependencies**: Reorder independent legal installations to prioritize target dependencies.
3. **Validate Progress**: After each installation, use `inspect` to confirm available outputs align with the target and identify irrelevant installations.
4. **Submit Immediately**: Use `submit_installation` when all required outputs are ready to prevent unnecessary actions.


## Submission Protocol

- Call `submit_installation` immediately when required outputs are achieved (e.g., after `layout_ready`).
- Verify target readiness via `inspect` before submission: ensure the required output is explicitly in `available_outputs`.
- Avoid delayed submissions to minimize resource waste.


## Efficiency Practices

- Focus installation on components directly contributing to the required output (e.g., `preview_ready`).
- Skip optional components like Export, Font, or Preview unless explicitly needed.
- Verify work unit availability before installations to avoid wasted resources.


## Prerequisite Verification

1. **Dependency Check**: Use `inspect` to validate all prerequisites for a component before installation. Example: Export requires Layout and Runtime; PDF requires Layout and Export.
2. **Installation Block**: If a component fails due to unmet prerequisites, stop all further installations and submit with available outputs.
3. **Pre-Installation Audit**: Confirm dependencies via `inspect` for every component (e.g., verify `layout_ready` before installing `preview_ready`).


## Dependency Sequences

Install foundational components (Runtime, Glyph, Font) first to enable higher-level components. Follow this logical chain: Runtime → Glyph → Font → Text → Layout → Screen. Specific dependencies:
- **Export** requires: Runtime, Glyph, Font, Text, Layout, PDF
- **Preview** requires: Raster, Screen
- **Print** requires: Layout, Font

Example sequence for Export: `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` → `layout_ready` → `pdf_ready` → `export_ready`


## Target Focus

1. **Scope Minimization**: Install only components explicitly required for the target output. For `pdf_ready`, focus on PDF, Layout, and Export; avoid Glyph, Raster, or unrelated components.
2. **Work Unit Efficiency**: Prioritize prerequisite components (e.g., Runtime → Layout → Export) to ensure valid sequences and conserve work units.
3. **Output Focus**: Avoid installing components that do not directly contribute to the target output (e.g., skip Font installation for a `glyph_ready` target).

- [dependency-patterns](references/dependency-patterns.md)


## File references/dependency-patterns.md

---
name: dependency-patterns
description: Common component dependencies and installation sequences
---

# Component Dependency Patterns

## Core Dependencies
- **Export** requires: Runtime, Glyph, Font, Text, Layout, PDF
- **Preview** requires: Raster, Screen
- **Print** requires: Layout, Font

## Installation Sequence Example
To install `export_ready`:
1. Install `runtime_ready`
2. Install `glyph_ready`
3. Install `font_ready`
4. Install `text_ready`
5. Install `layout_ready`
6. Install `pdf_ready`
7. Finally install `export_ready`

## Validation Check
Before submitting, use `inspect` to confirm:
```plaintext
"export_ready" in available_outputs
```

