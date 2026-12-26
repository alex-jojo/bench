---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Dependency-Aware Workflow

1. **Install foundational components first**: Follow core infrastructure sequence: Runtime → Glyph → Font → Text → Raster → Print/Preview. Adjust based on required output (e.g., PDF requires Layout/Raster first).
2. **Verify prerequisites with inspect**: Confirm dependencies (e.g., Layout/Raster for PDF) before installation using the `inspect` tool.
3. **Target-specific installation**: Only install components directly required for the requested output (e.g., skip `install_glyph` if `font_ready` is already present).
4. **Optimize work unit usage**: Track remaining resources, leave 1-2 units as buffer, and submit immediately when required_output is achieved.
5. **Submit verification**: Confirm required_output (e.g., `export_ready`, `print_ready`) is explicitly in `available_outputs` before calling `submit_installation`.
6. **Avoid speculative installs**: Do not install components beyond what's needed for the target output.


## New Section

## Resource Management

- Monitor work units and prioritize critical steps to avoid exhaustion.
- Maintain a buffer of 1-2 work units for final verification and submission.
- Use `inspect` after installing critical components to confirm readiness and prevent invalid sequences.

## Submission Verification

## Submission Verification

- Only call `submit_installation` when all target outputs (e.g., `export_ready`, `print_ready`) are explicitly listed in `available_outputs`.
- Check required_output status after each installation to ensure compliance with task rules.
- Avoid premature submission without exact output confirmation.

# Component upgrade skill

## Minimalist Installation Principles

- Install only components directly required for the target output.
- Skip non-dependent components (e.g., avoid `install_layout` if `layout_ready` is not needed).
- Use dependency chains to avoid irreversible failures (e.g., Runtime → Glyph → Font → Text → Raster → Print/Preview).