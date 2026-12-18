# Install Export, Preview, and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export, Preview, and Print components to meet the target requirements while respecting dependencies and resource limits.

## Possible Strategies
Install required components in prerequisite order using available resources, verify all required outputs are ready before submission.

## Retrieved Lessons
- **Prerequisite Dependency Check**: Install components only after their prerequisites are met (e.g., `preview_ready` requires `runtime_ready`, `glyph_ready`, and `font_ready`).
- **Target-Focused Installation**: Install only components necessary for the required output (`export_ready`, `preview_ready`, `print_ready`).
- **Single-Use Constraint**: Installing a component with missing prerequisites permanently voids the image. Avoid such actions unless explicitly required.

## Execution Checklist
1. **Inspect Initial State**: Confirm `font_ready`, `glyph_ready`, and `runtime_ready` are available in `available_outputs`.
2. **Install Export**: Execute `install_export` to produce `export_ready` (requires no additional prerequisites).
3. **Install Preview**: Execute `install_preview` to produce `preview_ready` (requires `font_ready`, `glyph_ready`, and `runtime_ready`).
4. **Install Print**: Execute `install_print` to produce `print_ready` (requires `preview_ready`).
5. **Submit Installation**: Use `submit_installation` when all required outputs (`export_ready`, `preview_ready`, `print_ready`) are in `available_outputs`.

## Cautions
- Installing duplicate components voids the image.
- Resource limits (11 work units) must be respected.
- Prerequisite components must be available before installation.
- Installing components with missing prerequisites (e.g., `print_ready` without `preview_ready`) voids the image.

Current observations and environment feedback always override this skill.