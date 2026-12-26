# Install Preview and Print Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Installs `preview_ready` and `print_ready` components using existing foundational dependencies from starting_stock.

## Possible Strategies
1. Validate that all prerequisite components (`runtime_ready`, `glyph_ready`, `font_ready`, `raster_ready`, `screen_ready`) are already available from starting_stock.
2. Install `preview_ready` using `install_preview` as no additional dependencies are required.
3. Install `print_ready` using `install_print` as all prerequisites are already met.
4. Submit the installation once both outputs are confirmed.

## Retrieved Lessons
- **dependency-cu03-cu03-r13**: Confirms `print_ready` requires `font_ready` and `raster_ready` (already present) after foundational components.
- **install-runtime-and-glyph**: Ensures foundational components (`runtime_ready`, `glyph_ready`) are already available.
- **dependency-cu03-cu03-r12**: Validates that `preview_ready` requires `runtime_ready`, `glyph_ready`, `font_ready`, `raster_ready`, and `screen_ready` (all present).

## Execution Checklist
- **State Check**: Confirm `runtime_ready`, `glyph_ready`, `font_ready`, `raster_ready`, and `screen_ready` are in `available_outputs` (starting_stock guarantees these).
- **Install Preview**: Execute `install_preview` to produce `preview_ready`.
- **Install Print**: Execute `install_print` to produce `print_ready`.
- **Submit**: Use `submit_installation` when both `preview_ready` and `print_ready` are in `available_outputs`.

## Cautions
- **Prerequisite Validation**: Do not install if any foundational components are missing (e.g., `runtime_ready` or `font_ready`).
- **Work Unit Limit**: 11 work units are available; installing two components consumes 2 units (leaving 9).
- **Submission Only**: Submit only when both `preview_ready` and `print_ready` are confirmed in `available_outputs`.

Current observations and environment feedback always override this skill.