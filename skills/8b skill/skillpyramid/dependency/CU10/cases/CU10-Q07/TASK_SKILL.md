# Install Export and Print Components with Dependencies

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components with their required dependencies, ensuring all prerequisites are met before installation.

## Possible Strategies
1. Install Runtime as a prerequisite for both Export and Print
2. Install common dependencies required by both components
3. Install Export and Print components in the correct order
4. Verify all required outputs are ready before submission

## Retrieved Lessons
- **Runtime Dependency**: Both Export and Print require Runtime (dependency-cu10-cu10-r13, dependency-cu10-cu10-r01)
- **Component Sequence**: Print requires Preview which needs Runtime (dependency-cu10-cu10-r14)
- **Prerequisite Management**: Components must be installed in dependency order to avoid voiding the image (dependency-cu10-cu10-r13)

## Execution Checklist
1. **Verify Initial State**: Confirm no pre-installed components (starting_stock indicates none)
2. **Install Runtime**: Use `install_runtime` to produce `runtime_ready` (consumes 1 work unit)
3. **Install Preview**: Use `install_preview` to produce `preview_ready` (consumes 1 work unit)
4. **Install Glyph**: Use `install_glyph` to produce `glyph_ready` (consumes 1 work unit)
5. **Install Font**: Use `install_font` to produce `font_ready` (consumes 1 work unit)
6. **Install Text**: Use `install_text` to produce `text_ready` (consumes 1 work unit)
7. **Install Raster**: Use `install_raster` to produce `raster_ready` (consumes 1 work unit)
8. **Install Print**: Use `install_print` to produce `print_ready` (consumes 1 work unit)
9. **Install Export**: Use `install_export` to produce `export_ready` (consumes 1 work unit)
10. **Submit Installation**: Call `submit_installation` when both `export_ready` and `print_ready` are confirmed

## Cautions
- Installing without checking prerequisites will void the image
- Only 1 release candidate available - use efficiently
- Work units are limited (11 available) - optimize installation order
- Ensure all components are installed before submission
- Verify `runtime_ready` is available before installing Preview or Print
- Monitor remaining calls (13 available) to avoid exceeding limits