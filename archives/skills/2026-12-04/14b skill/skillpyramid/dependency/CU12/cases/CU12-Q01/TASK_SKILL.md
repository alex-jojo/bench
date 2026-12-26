# Export and Preview Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Preview components on a workstation with minimal resource use when they are not already present in the starting stock.

## Possible Strategies
1. Verify absence of `export_ready` and `preview_ready` in available outputs.
2. Install `export_ready` directly if not present (no known prerequisites).
3. Install `layout_ready`, `raster_ready`, and `screen_ready` in sequence as prerequisites for `preview_ready`.
4. Submit once both `export_ready` and `preview_ready` are confirmed.

## Retrieved Lessons
- **dependency-cu12-cu12-r16**: Preview installation requires `layout`, `raster`, and `screen` in sequence. Avoid speculative installations without confirmed prerequisites.
- **component-installation-dependency-management**: Verify dependencies before installation. Submit immediately when required outputs are ready.
- **dependency-cu12-cu12-r04**: Ensure prerequisites like `runtime_ready` are already present (confirmed in starting_stock).

## Execution Checklist
1. **Inspect** available_outputs to confirm absence of `export_ready` and `preview_ready`.
2. **Install_export** if `export_ready` is missing (consumes 1 work unit).
3. **Install_layout** if `layout_ready` is missing (consumes 1 work unit).
4. **Install_raster** if `raster_ready` is missing (consumes 1 work unit).
5. **Install_screen** if `screen_ready` is missing (consumes 1 work unit).
6. **Install_preview** if `preview_ready` is missing (consumes 1 work unit).
7. **Submit_installation** when both `export_ready` and `preview_ready` are confirmed in available_outputs.

## Cautions
- Avoid installing components already present in starting_stock (e.g., `font_ready`, `glyph_ready`, `runtime_ready`, `text_ready`).
- Ensure work_units ≥ 2 before initiating installations (export + preview require 2 units minimum).
- Do not assume dependencies between Export/Preview and other components unless explicitly observed.
- Submit immediately when required outputs are ready to avoid unnecessary installations that may void the image.

Current observations and environment feedback always override this skill.