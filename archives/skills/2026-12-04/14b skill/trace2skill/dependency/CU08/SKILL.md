# Complete skill directory

## File SKILL.md

---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Dependency Verification & Prerequisite Management

1. **Pre-Installation Inspection**: Use `inspect` to verify available outputs and cross-reference dependencies (e.g., PDF requires `runtime_ready`).
2. **Prerequisite Mapping**: Identify foundational components for the target output (e.g., Runtime → Glyph → Font → Text → Layout → Raster → PDF for PDF export).
3. **Strategic Inspection Use**: Validate installation readiness via `inspect` before each step. If prerequisites are missing, install them first.
4. **Mental Dependency Map**: Create an early mental map of component dependencies to avoid irreversible failures (e.g., install runtime before PDF).

## Installation Planning & Resource Allocation
- Prioritize dependencies first (e.g., ensure `layout_ready` is available before `export_ready`).
- Reuse supplied outputs and avoid redundant installations by checking `available_outputs` via `inspect`.
- Focus on required outputs only; skip components not contributing to the target (e.g., Font/Glyph for Preview).
- Allocate work units to sequences that minimize total consumption (e.g., install only components directly needed for `pdf_ready`).


## Verification Process

### Incremental Validation
- After each installation, inspect `available_outputs` to confirm readiness (e.g., `runtime_ready`, `glyph_ready`).
- Track `episode_completed_operations` to validate dependency satisfaction.
- Avoid reinstalling components already marked as ready.

### Pre-Installation Checks
- Inspect `available_outputs` and `starting_stock` before installation.
- Confirm required_output dependencies are explicitly identified.
- Validate work unit availability before initiating installations.


## Submission Guidelines
- Submit immediately when `required_output` is present in `available_outputs`. Further installations are unnecessary and risk failure.
- Validate system state with `inspect` before submission to avoid irreversible failures.
- Execute `submit_installation` as the final action when all requirements are met.


## Critical Failure Prevention
- DO NOT install components without verifying their relevance to the target output's dependency graph.
- DO NOT attempt installations without confirming all prerequisites are satisfied via inspection.
- Always submit only when the required output and its dependencies are fully validated.


## References

- [Dependency Sequences](references/dependency-sequences.md): Detailed installation order examples for common component dependencies.


## File references/dependency-sequences.md

---
name: dependency-sequences
description: Example component installation sequences for common dependencies
---

# Dependency Sequences Reference

## Typical Installation Order for PDF Component

1. **Runtime** (foundation for all components)
2. **Glyph** (character shaping)
3. **Font** (typeface rendering)
4. **Text** (text layout)
5. **Layout** (final composition)
6. **Raster** (image generation)
7. **PDF** (final export)

This sequence ensures all prerequisites for `pdf_ready` are satisfied. Always verify intermediate outputs like `layout_ready` and `raster_ready` are present before proceeding.

