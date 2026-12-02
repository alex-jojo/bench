# Install Export and Print Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install `export_ready` and `print_ready` components using existing foundational elements from starting_stock.

## Possible Strategies
1. Confirm foundational components (runtime_ready, glyph_ready, font_ready, raster_ready) are already available from starting_stock
2. Install `export_ready` directly as no dependencies are required
3. Install `print_ready` after verifying all prerequisites are met
4. Submit installation once both required outputs are confirmed

## Retrieved Lessons
- **dependency-cu03-cu03-r13**: Print requires runtime/glyph foundation and sequential dependencies (font/raster)
- **install-runtime-and-glyph**: Foundational installation pattern for prerequisite components
- **dependency-cu03-cu03-r14**: Print dependency chain requires font/raster after foundation

## Execution Checklist
1. **Inspect** available_outputs to confirm:
   - runtime_ready (from starting_stock)
   - glyph_ready (from starting_stock)
   - font_ready (from starting_stock)
   - raster_ready (from starting_stock)
2. **Install export** using `install_export` (no prerequisites needed)
3. **Install print** using `install_print` (requires font_ready and raster_ready from starting_stock)
4. **Submit installation** via `submit_installation` when both `export_ready` and `print_ready` are confirmed

## Cautions
- Do not install already-ready components (font/raster) as it will void the image
- Ensure all prerequisites are met before installing print
- Work units are limited (11 available) - this workflow consumes 2 units
- Submission requires both required outputs to be in available_outputs
Current observations and environment feedback always override this skill.