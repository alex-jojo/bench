# Install Preview for Target

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview component to achieve `preview_ready` and submit the workstation.

## Possible Strategies
1. Check if `preview_ready` is already available. If not, install it.
2. Ensure all prerequisites for `preview_ready` are installed (e.g., `raster_ready`, `screen_ready`).
3. Submit the workstation once `preview_ready` is confirmed.

## Retrieved Lessons
- **dependency-cu03-cu03-r11**: Installation sequence for `preview_ready` requires `runtime_ready`, `glyph_ready`, `font_ready`, `raster_ready`, `screen_ready`, and `preview_ready`.
- **dependency-cu03-cu03-r12**: `install_preview` failed due to missing prerequisites, highlighting the need for prerequisite checks.
- **dependency-cu03-cu03-r19**: `text_ready` is a critical component in sequences, but not directly required for `preview_ready`.

## Execution Checklist
1. **Inspect** the current state to confirm `preview_ready` is not available.
2. **Install** `raster_ready` if not already present (required for `preview_ready`).
3. **Install** `screen_ready` if not already present (required for `preview_ready`).
4. **Install** `preview_ready` after ensuring all prerequisites are met.
5. **Submit** the workstation once `preview_ready` is confirmed.

## Cautions
- Installing a component that is already ready or with missing prerequisites voids the image and ends the order.
- Always verify prerequisites before installing `preview_ready`.
- Submit only when all required outputs (`preview_ready`) are confirmed.