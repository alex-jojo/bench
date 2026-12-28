# Install Export and Preview for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Preview components to achieve the required outputs `export_ready` and `preview_ready`, leveraging pre-existing components like `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready`.

## Possible Strategies
1. **Inspect Current State**: Verify available outputs and remaining resources to confirm no missing prerequisites for `export_ready` and `preview_ready`.
2. **Install Required Components**: Directly install `export_ready` and `preview_ready` since no prerequisites are missing from the starting stock.
3. **Submit Installation**: Finalize the work order once both components are confirmed as ready.

## Retrieved Lessons
- **dependency-cu03-cu03-r11**: Validate installation sequences for `preview_ready` by ensuring prerequisites (e.g., `runtime_ready`) are met.
- **dependency-cu03-cu03-r19**: Use validated sequences for `text_ready` installation, though not directly relevant here.
- **dependency-cu03-cu03-r18**: Ensure prerequisite validation for `screen_ready`, though not required here.

## Execution Checklist
1. **Inspect** the current image to confirm `export_ready` and `preview_ready` are not already present.
2. **Install Export**: Use `install_export` to produce `export_ready`.
3. **Install Preview**: Use `install_preview` to produce `preview_ready`.
4. **Submit**: Call `submit_installation` once both outputs are confirmed in `available_outputs`.

## Cautions
- Avoid reinstalling components already marked as ready (e.g., `font_ready`, `glyph_ready`).
- Ensure sufficient work units (11 available) for installations.
- If `install_preview` fails due to missing prerequisites, reattempt after installing required dependencies (e.g., `layout_ready` or `pdf_ready`).

Current observations and environment feedback always override this skill.