# Preview Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview component (`preview_ready`) on a workstation when it is the only missing output, ensuring all prerequisite components are installed first.

## Possible Strategies
1. Check if `preview_ready` is already present in `available_outputs`.
2. If missing, install required prerequisites in sequence: `text`, `raster`, `screen`, then `preview`.
3. Submit when `preview_ready` is achieved.

## Retrieved Lessons
- **dependency-cu12-cu12-r11** (Preview Installation Sequence): Confirms that `preview_ready` requires prior installation of `text_ready`, `raster_ready`, and `screen_ready` in addition to existing components like `runtime_ready`, `glyph_ready`, and `font_ready`.
- **dependency-cu12-cu12-r04** (Font Installation Prerequisites): Demonstrates how to verify existing outputs before proceeding with installations.
- **dependency-cu12-cu12-r16** (Raster Installation Prerequisites): Highlights the importance of installing prerequisites like `text_ready` and `layout_ready` before attempting to install `raster_ready`.

## Execution Checklist
1. **Inspect** the current `available_outputs` to confirm if `preview_ready` is already present.
2. If `preview_ready` is missing:
   - Check if `text_ready` is present. If not, install `text` using `install_text`.
   - Check if `raster_ready` is present. If not, install `raster` using `install_raster` (requires `text_ready`, `glyph_ready`, `font_ready`, and `layout_ready`).
   - Check if `screen_ready` is present. If not, install `screen` using `install_screen`.
   - Install `preview` using `install_preview`.
3. **Submit** the work image using `submit_installation` once `preview_ready` is confirmed in `available_outputs`.

## Cautions
- Installing `preview` without its prerequisites (e.g., `text`, `raster`, `screen`) will void the image.
- Work units are limited (11 available). Avoid redundant installations or inspections.
- If `text_ready`, `raster_ready`, or `screen_ready` are already present in `starting_stock`, skip their installation to conserve resources.
- Always verify `available_outputs` before installing components to avoid conflicts.

Current observations and environment feedback always override this skill.