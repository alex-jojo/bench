# Print Ready Installation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to achieve `print_ready` output with minimal calls, leveraging existing `glyph_ready` and `runtime_ready` components from starting_stock.

## Possible Strategies
1. Verify `glyph_ready` and `runtime_ready` are available from starting_stock
2. Sequentially install required dependencies: `font`, `text`, `layout`, `raster`
3. Install `print` component
4. Submit installation when all prerequisites are confirmed

## Retrieved Lessons
- **runtime-glyph-installation**: Confirms `runtime_ready` and `glyph_ready` are foundational prerequisites
- **dependency-cu07-cu07-r13**: Demonstrates sequential installation of `font`, `text`, `layout`, `raster`, and `print` for print readiness
- **dependency-cu07-cu07-r19**: Validates installation sequence of `font` → `text` for text readiness

## Execution Checklist
1. **Initial Inspection**: Use `inspect` to confirm `glyph_ready` and `runtime_ready` are in `available_outputs` (already supplied)
2. **Install Font**: Execute `install_font` to produce `font_ready` (prerequisite for text)
3. **Install Text**: Execute `install_text` to produce `text_ready` (prerequisite for layout)
4. **Install Layout**: Execute `install_layout` to produce `layout_ready` (prerequisite for raster)
5. **Install Raster**: Execute `install_raster` to produce `raster_ready` (prerequisite for print)
6. **Install Print**: Execute `install_print` to produce `print_ready` (target output)
7. **Final Submission**: Execute `submit_installation` when all required outputs are confirmed

## Cautions
- **Prerequisite Validation**: Installing any component with missing prerequisites voids the image. Verify each component's availability before installation
- **Resource Management**: Each installation consumes 1 work unit. Starting with 11 units allows for 5 installations (font, text, layout, raster, print) with 6 units remaining
- **Submission Requirements**: Submit only when `print_ready` is confirmed. Do not submit with incomplete components
- **Dependency Chain**: The observed success trajectory requires sequential installation of all components in this order. Reordering may cause irreversible failures