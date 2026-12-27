# Install Preview and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview and Print components to achieve the required outputs `preview_ready` and `print_ready` with minimal resource usage.

## Possible Strategies
1. Inspect the current state to confirm `preview_ready` and `print_ready` are not already available.
2. Install the missing components in any order (Preview first, then Print, or vice versa).
3. Submit the work order once both components are ready.

## Retrieved Lessons
- Use `inspect` to verify available outputs before installation.
- Install components only if they are not already ready (to avoid voiding the image).
- Prioritize minimal calls to meet resource constraints.

## Execution Checklist
1. **Inspect** the current image to confirm `preview_ready` and `print_ready` are not present in `available_outputs`.
2. **Install Preview** using `install_preview` to produce `preview_ready`.
3. **Install Print** using `install_print` to produce `print_ready`.
4. **Submit** the work order via `submit_installation` when both `preview_ready` and `print_ready` are confirmed.

## Cautions
- Avoid installing components already in `starting_stock` (e.g., `font_ready`, `glyph_ready`, `runtime_ready`).
- Ensure `work_units` are sufficient for two installations (11 available is adequate).
- If `install_preview` or `install_print` fails due to missing prerequisites, investigate unlisted dependencies (though none are expected here).
- Submit only when both required outputs are confirmed in `available_outputs`.

Current observations and environment feedback always override this skill.