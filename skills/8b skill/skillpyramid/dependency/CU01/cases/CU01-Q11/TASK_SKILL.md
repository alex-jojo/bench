# Install Preview and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components to meet the target output requirements while minimizing calls and adhering to dependency constraints.

## Possible Strategies
1. **Verify Starting Stock**: Confirm pre-installed components (font_ready, glyph_ready, raster_ready, runtime_ready, screen_ready, text_ready) to avoid redundant installations.
2. **Install Print First**: Use the validated sequence from `dependency-cu01-cu01-r13` to install `print_ready` after ensuring `runtime_ready`, `glyph_ready`, and `raster_ready` are present.
3. **Install Preview**: Validate prerequisites for `preview_ready` using insights from `dependency-cu01-cu01-r06` and `dependency-cu01-cu01-r08`, prioritizing `raster_ready` and other available components.
4. **Submit**: Confirm both `preview_ready` and `print_ready` are in `available_outputs` before final submission.

## Retrieved Lessons
- **Print Dependency Sequence** (`dependency-cu01-cu01-r13`): `print_ready` requires `runtime_ready`, `glyph_ready`, and `raster_ready` (already in starting stock). Install `print_ready` directly.
- **Preview Prerequisite Check** (`dependency-cu01-cu01-r06`): `preview_ready` failed previously due to missing prerequisites. Ensure `raster_ready` and other implicit dependencies (e.g., `layout_ready`) are installed if required.
- **Sequential Installation** (`dependency-cu01-cu01-r08`): Avoid unnecessary components. Install only `preview_ready` and `print_ready` if prerequisites are met.

## Execution Checklist
1. **Inspect Initial State**:  
   - Use `inspect` to confirm `font_ready`, `glyph_ready`, `raster_ready`, `runtime_ready`, `screen_ready`, and `text_ready` are present.  
   - Verify `preview_ready` and `print_ready` are not already in `available_outputs`.

2. **Install Print Component**:  
   - Execute `install_print` to produce `print_ready`.  
   - Check if `print_ready` is added to `available_outputs` (no prerequisite failures expected).

3. **Install Preview Component**:  
   - If `preview_ready` prerequisites are met (e.g., `raster_ready`), execute `install_preview`.  
   - If prerequisites are missing, prioritize installing required components (e.g., `layout_ready`) before retrying `install_preview`.

4. **Submit Workstation**:  
   - Use `submit_installation` only when both `preview_ready` and `print_ready` are confirmed in `available_outputs`.  
   - Ensure remaining work units (≥9) and calls (≥11) are sufficient for submission.

## Cautions
- **Prerequisite Risks**: `preview_ready` may require unlisted components (e.g., `layout_ready`). If installation fails, investigate missing dependencies before retrying.
- **Work Unit Limits**: Installing two components consumes 2 work units, leaving 9. Avoid unnecessary steps to preserve resources.
- **Order Sensitivity**: Installing `preview_ready` before `print_ready` may violate implicit dependencies. Follow the validated sequence for reliability.
- **Submission Validation**: Always confirm both outputs are in `available_outputs` before submitting to avoid voiding the image.