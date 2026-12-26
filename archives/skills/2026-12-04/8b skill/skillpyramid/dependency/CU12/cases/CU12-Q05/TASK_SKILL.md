# Preview and Print Installation Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components to meet the target output requirements while validating dependencies and ensuring submission only when both outputs are ready.

## Possible Strategies
1. **Dependency Validation**: Confirm prerequisites for Preview (layout, raster) and Print (none confirmed) before installation.
2. **Sequential Installation**: Install required components in an order that avoids voiding the image.
3. **Submission Check**: Only submit when both `preview_ready` and `print_ready` are explicitly in `available_outputs`.

## Retrieved Lessons
- **Print Installation**: `install_print` directly produces `print_ready` without confirmed dependencies (dependency-cu12-cu12-r13).
- **Preview Dependencies**: `preview_ready` may require `layout_ready` and `raster_ready` (dependency-cu12-cu12-r12).
- **Prerequisite Checks**: Always verify available outputs before installation (component-installation-dependency-verification).

## Execution Checklist
1. **Inspect Initial State**: Use `inspect` to confirm `font_ready`, `glyph_ready`, `runtime_ready` are available.
2. **Install Layout**: Execute `install_layout` to produce `layout_ready` (required for Preview).
3. **Install Raster**: Execute `install_raster` to produce `raster_ready` (required for Preview).
4. **Install Preview**: Execute `install_preview` to produce `preview_ready` after prerequisites are met.
5. **Install Print**: Execute `install_print` to produce `print_ready` directly.
6. **Verify Outputs**: Use `inspect` to confirm `preview_ready` and `print_ready` are in `available_outputs`.
7. **Submit**: Call `submit_installation` only when both outputs are explicitly available.

## Cautions
- **Prerequisite Risks**: Missing `layout_ready` or `raster_ready` will void the image during Preview installation.
- **Work Unit Limits**: 11 work units are available; ensure installations fit within this limit.
- **Submission Validity**: Submission fails if either `preview_ready` or `print_ready` is missing from `available_outputs`.
- **Irreversible Failures**: Installing redundant components or missing prerequisites ends the order permanently.

Current observations and environment feedback always override this skill.