# Ordered Component Installation for Export and Preview

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Preview components in the correct sequence to achieve the required outputs, respecting dependency rules and resource constraints.

## Possible Strategies
1. **Verify Current State**: Use `inspect` to confirm available outputs and remaining resources.
2. **Install Missing Components**: Install Export first, followed by Screen (prerequisite for Preview), then Preview.
3. **Submit When Ready**: Confirm both `export_ready` and `preview_ready` are present before submitting.

## Retrieved Lessons
- **ordered-component-installation-for-output**: Follow dependency chains and single-use constraints.
- **dependency-cu06-cu06-r11**: Preview requires `runtime`, `glyph`, `font`, and `screen` (already present except `screen`).

## Execution Checklist
1. **Inspect Current State**: 
   - Confirm `export_ready` and `preview_ready` are not in `available_outputs`.
   - Verify `runtime_ready`, `glyph_ready`, `font_ready`, and `text_ready` are present (starting_stock).
2. **Install Export**:
   - Use `install_export` to produce `export_ready`.
   - Ensure no missing prerequisites (none required for Export).
3. **Install Screen**:
   - Use `install_screen` to produce `screen_ready` (prerequisite for Preview).
   - Confirm `screen_ready` is added to `available_outputs`.
4. **Install Preview**:
   - Use `install_preview` to produce `preview_ready`.
   - Ensure all prerequisites (`runtime`, `glyph`, `font`, `screen`) are ready.
5. **Submit Installation**:
   - Use `submit_installation` only when both `export_ready` and `preview_ready` are explicitly in `available_outputs`.

## Cautions
- **Single-Use Installation**: Do not reinstall already-ready components (e.g., `runtime`, `glyph`, `font`).
- **Dependency Chain**: Install `screen` before `preview` to avoid voiding the image.
- **Resource Management**: Use work units efficiently (11 available, 3 required for this task).
- **Submission Validation**: Submit only when both required outputs are confirmed in `available_outputs`.

Current observations and environment feedback always override this skill.