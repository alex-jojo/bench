# Install Preview and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview and Print components on a workstation to meet the required output of `preview_ready` and `print_ready`, leveraging existing starting stock components and single-use installation constraints.

## Possible Strategies
1. **Inspect Current State**: Verify which components are already ready (`export_ready` is already present, but `preview_ready` and `print_ready` are not).
2. **Install Missing Prerequisites**: Install `screen_ready` (required for `preview_ready`) if not already present.
3. **Install Preview**: Install `install_preview` after ensuring all dependencies (runtime, font, glyph, screen) are met.
4. **Install Print**: Install `install_print` after confirming all required dependencies (e.g., `layout_ready`) are present.
5. **Submit**: Finalize the work order once all requested outputs are ready.

## Retrieved Lessons
- **Ordered Installation**: Follow the sequence `install_runtime`, `install_glyph`, `install_font`, `install_screen`, `install_preview` for `preview_ready` (from `dependency-cu06-cu06-r11`).
- **Dependency Chain**: `print_ready` requires `layout_ready` (from `starting_stock`), which is already present.

## Execution Checklist
1. **Inspect Available Outputs**:
   - Use `inspect` to confirm `preview_ready` and `print_ready` are not in `available_outputs`.
   - Check if `screen_ready` is missing (required for `preview_ready`).

2. **Install Screen**:
   - If `screen_ready` is not present, install it using `install_screen`.

3. **Install Preview**:
   - Install `install_preview` after confirming `runtime_ready`, `font_ready`, `glyph_ready`, and `screen_ready` are all present.

4. **Install Print**:
   - Install `install_print` after ensuring `layout_ready` is present (already in starting stock).

5. **Submit Installation**:
   - Use `submit_installation` only when `preview_ready` and `print_ready` are explicitly in `available_outputs`.

## Cautions
- **Single-Use Installation**: Do not reinstall components already ready (e.g., `runtime_ready`, `font_ready`). This voids the image.
- **Dependency Order**: Install components in the correct sequence (e.g., `screen_ready` before `preview_ready`).
- **Resource Management**: Ensure work units are sufficient for each installation. The starting stock has 11 work units, which should suffice for 3 installations.
- **Submission Validation**: Submit only when all required outputs (`export_ready`, `preview_ready`, `print_ready`) are confirmed as ready.

Current observations and environment feedback always override this skill.