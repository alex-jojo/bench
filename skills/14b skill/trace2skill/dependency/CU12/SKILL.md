# Complete skill directory

## File SKILL.md

---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


See [references/dependency-examples.md](references/dependency-examples.md) for full dependency chains and [references/submission-checklist.md](references/submission-checklist.md) for validation steps.


## Resource Conservation
Install target components last in their dependency chain to preserve work units and avoid image voiding. Sequential installation ensures optimal resource usage.


## Immediate Submission Rule
Submit the work order as soon as the required output is ready. Do not proceed with additional installations after the target is achieved. Submit via `submit_installation` only when all requested outputs are explicitly ready in `available_outputs`.


## Target-Centric Installation
Install only components explicitly required by the target output. Avoid installing unrelated components like Font or Layout when the target is Print. Prioritize required outputs by analyzing the `required_output` parameter to identify necessary components (e.g., `screen_ready`).


## Installation Protocol

1. **Inspect first**: Always use `inspect` to analyze `available_outputs` and identify required prerequisites for target components.
2. **Target focus**: Install only components explicitly required for the requested output (e.g., `layout_ready` or `raster_ready` for `preview_ready`).
3. **Leverage inspection for dependencies**: After each installation, use `inspect` to infer implicit dependencies between components and adjust the installation sequence accordingly.
4. **Avoid waste**: Do not install components not explicitly listed as prerequisites in the task's dependency graph or required by the target output.


## Dependency Chain Requirements

### Core Installation Sequence
Follow this base dependency order for critical components:
1. Runtime (`install_runtime` → `runtime_ready`)
2. Glyph (`install_glyph` → `glyph_ready`)
3. Font (`install_font` → `font_ready`)
4. Text (`install_text` → `text_ready`)
5. Raster (`install_raster` → `raster_ready`)

### Conditional Extensions
Depending on the required output:
- **Export**: Add Layout (`install_layout` → `layout_ready`), PDF (`install_pdf` → `pdf_ready`), then Export (`install_export` → `export_ready`)
- **Screen/Preview**: Add Screen (`install_screen` → `screen_ready`), then Preview (`install_preview` → `preview_ready`)
- **Print**: Add Print (`install_print` → `print_ready`)

### Validation Checkpoints
- Before installing any component, confirm via `inspect` that all prerequisites are satisfied.
- After installing a component, verify it appears in `available_outputs` before proceeding.
- Optimize work units by prioritizing minimal installations and avoiding redundant steps.


### Submission Validation
Only submit when the target output (e.g., `export_ready`) appears in `available_outputs`. Use `inspect` to confirm readiness before calling `submit_installation`.

## File references/dependency-examples.md

# Dependency Examples

Full dependency chains for all components:
- Core: Runtime → Glyph → Font → Text → Raster
- Export: Runtime → Glyph → Font → Layout → PDF → Export
- Screen/Preview: Runtime → Glyph → Font → Text → Raster → Screen → Preview
- Print: Runtime → Glyph → Font → Text → Raster → Print

## File references/submission-checklist.md

# Submission Checklist

Validation steps:
1. Confirm required outputs in `available_outputs`
2. Use `inspect` to verify dependencies
3. Ensure work_units are sufficient for remaining steps

