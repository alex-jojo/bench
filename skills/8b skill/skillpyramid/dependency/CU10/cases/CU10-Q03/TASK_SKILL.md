# Install Print Component and Submit

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Installs the Print component to achieve `print_ready` output and submits the completed workstation.

## Possible Strategies
1. Verify `runtime_ready` is available from starting_stock
2. Install `preview_ready` as a prerequisite for `print_ready`
3. Install `print_ready` component
4. Submit the completed installation

## Retrieved Lessons
- **Runtime Dependency**: Must install `runtime_ready` first (already available in starting_stock)
- **Preview Prerequisite**: `print_ready` requires `preview_ready` (from dependency-cu10-cu10-r14)
- **Single-Use Constraint**: Installing components with missing prerequisites voids the image (from common_instructions)

## Execution Checklist
1. **Check Available Outputs**: Confirm `glyph_ready` and `runtime_ready` are present in starting_stock
2. **Install Preview**: Execute `install_preview` to produce `preview_ready` (requires `runtime_ready`)
3. **Install Print**: Execute `install_print` to produce `print_ready` (requires `preview_ready`)
4. **Submit Installation**: Call `submit_installation` when `print_ready` is confirmed in available_outputs

## Cautions
- Installing `print` without `preview_ready` will void the image
- Ensure no other missing prerequisites exist (e.g., `layout_ready`, `raster_ready`)
- Submit only when all required outputs (`print_ready`) are complete
- Work units: 11 available (sufficient for 2 installations + 1 submission)