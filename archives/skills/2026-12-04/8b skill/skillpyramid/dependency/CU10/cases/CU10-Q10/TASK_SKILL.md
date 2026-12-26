# Install Preview Component for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview component (`preview_ready`) when it is missing and its dependencies are satisfied, then submit the completed workstation.

## Possible Strategies
1. **Dependency Validation**: Confirm that all prerequisites for `preview_ready` are installed (e.g., `layout_ready`, `screen_ready`) using the `inspect` tool.
2. **Sequential Installation**: Install missing components in the required order to avoid voiding the image.
3. **Submission**: Submit the installation once `preview_ready` is confirmed.

## Retrieved Lessons
- **dependency-cu10-cu10-r11**: Sequential installation of `layout_ready` and `screen_ready` before `preview_ready` ensures prerequisites are met.
- **dependency-cu10-cu10-r01**: Install components in a sequence that avoids missing prerequisites (e.g., `runtime_ready`, `font_ready`, `glyph_ready` are already present in starting_stock).
- **dependency-cu10-cu10-r13**: Submit only when `preview_ready` is available in `available_outputs`.

## Execution Checklist
1. **Check Availability**: Use `inspect` to verify `preview_ready` is not in `available_outputs`.
2. **Install Layout**: If `layout_ready` is missing, execute `install_layout` to produce `layout_ready`.
3. **Install Screen**: If `screen_ready` is missing, execute `install_screen` to produce `screen_ready`.
4. **Install Preview**: Execute `install_preview` to produce `preview_ready`.
5. **Submit Installation**: Use `submit_installation` to finalize the order once `preview_ready` is confirmed.

## Cautions
- **Prerequisite Check**: Installing `preview_ready` without `layout_ready` or `screen_ready` will void the image. Ensure dependencies are installed first.
- **Resource Limits**: Use remaining work units efficiently (starting with 11 units, 13 calls available).
- **No Redundant Steps**: Avoid re-installing components already in `starting_stock` (e.g., `runtime_ready`, `font_ready`).

Current observations and environment feedback always override this skill.