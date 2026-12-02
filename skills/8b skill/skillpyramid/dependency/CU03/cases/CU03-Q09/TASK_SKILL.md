# Install Export, Preview, and Print Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Installs `preview_ready` and `print_ready` components using available foundational elements and required dependencies, ensuring all outputs are ready for submission.

## Possible Strategies
1. **Confirm Existing Components**: Verify `export_ready` is already available from starting_stock.
2. **Install Preview**: Use `layout_ready` and `text_ready` (already present) to install `preview_ready`.
3. **Install Raster**: Required for `print_ready`, install `raster_ready`.
4. **Install Print**: After `raster_ready`, install `print_ready`.
5. **Submit**: Confirm all required outputs (`export_ready`, `preview_ready`, `print_ready`) are available before submission.

## Retrieved Lessons
- **install-runtime-and-glyph**: Foundation components (`runtime_ready`, `glyph_ready`) are already present, so no need to reinstall.
- **dependency-cu03-cu03-r12**: Validate `layout_ready` and `text_ready` before installing `preview_ready`.
- **dependency-cu03-cu03-r13**: Install `raster_ready` before `print_ready` to meet prerequisites.

## Execution Checklist
1. **Inspect Initial State**: Confirm `export_ready` is available (already in starting_stock).
2. **Install Preview**:
   - Check `layout_ready` and `text_ready` are present (they are).
   - Execute `install_preview` to produce `preview_ready`.
3. **Install Raster**:
   - No prerequisites required for `raster_ready`.
   - Execute `install_raster` to produce `raster_ready`.
4. **Install Print**:
   - Confirm `raster_ready` is available (from previous step).
   - Execute `install_print` to produce `print_ready`.
5. **Submit Installation**:
   - Verify `export_ready`, `preview_ready`, and `print_ready` are in `available_outputs`.
   - Execute `submit_installation` to finalize the order.

## Cautions
- **Prerequisite Checks**: Ensure all prerequisites are met before installation to avoid voiding the image.
- **Work Units**: Monitor remaining work units (11 available) to avoid exceeding limits.
- **No Duplicates**: Do not reinstall components already present in starting_stock.
- **Order Sensitivity**: Install `raster_ready` before `print_ready` to meet dependencies.