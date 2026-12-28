# Install Preview and Print for Workstation Use

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview and Print components to achieve the required outputs of `preview_ready` and `print_ready`, leveraging standardized installation workflows while respecting component dependencies and resource constraints.

## Possible Strategies
1. **Confirm Prerequisites**: Verify that all required components (text, layout, screen, raster, pdf) are installed before installing Preview and Print.
2. **Install in Sequence**: Follow the dependency order for both Preview and Print, ensuring no component is installed before its prerequisites.
3. **Submit When Ready**: Only submit after all required outputs (`preview_ready` and `print_ready`) are confirmed.

## Retrieved Lessons
- **Dependency-cu07-cu07-r11**: Install components in sequence for `preview_ready` (runtime → glyph → font → text → layout → screen → preview).
- **Dependency-cu07-cu07-r13**: Install components in sequence for `print_ready` (runtime → glyph → font → text → layout → raster → pdf → print).

## Execution Checklist
1. **Inspect Current State**: Use `inspect` to confirm available outputs and remaining resources. Starting stock includes `font_ready`, `glyph_ready`, and `runtime_ready`.
2. **Install Missing Components**:
   - Install `text` (prerequisite for both Preview and Print).
   - Install `layout` (prerequisite for both Preview and Print).
   - Install `screen` (required for Preview).
   - Install `raster` (required for Print).
   - Install `pdf` (required for Print).
3. **Install Preview**:
   - Use `install_preview` after confirming `text`, `layout`, and `screen` are ready.
4. **Install Print**:
   - Use `install_print` after confirming `text`, `layout`, `raster`, and `pdf` are ready.
5. **Submit Installation**:
   - Use `submit_installation` only when both `preview_ready` and `print_ready` are confirmed in `available_outputs`.

## Cautions
- **Prerequisite Check**: Ensure all components required for Preview and Print are installed before attempting their installation. Missing prerequisites void the image.
- **Resource Constraints**: Verify `release_candidates` and `work_units` are sufficient for all installations.
- **Single-Use Installation**: Do not reinstall components already marked as ready. Installing a ready component voids the image.
- **Order Dependency**: Follow the exact sequence outlined in the retrieved skills to avoid voiding the image.

Current observations and environment feedback always override this skill.