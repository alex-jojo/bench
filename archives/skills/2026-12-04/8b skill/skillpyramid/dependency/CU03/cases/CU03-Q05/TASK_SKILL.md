# Install Preview and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Installs `preview_ready` and `print_ready` components on a workstation with existing foundational dependencies (font_ready, glyph_ready, runtime_ready).

## Possible Strategies
1. Validate existing dependencies (font_ready, glyph_ready, runtime_ready) from starting_stock
2. Install required components in parallel where possible
3. Submit installation when both outputs are confirmed

## Retrieved Lessons
- **dependency-cu03-cu03-r13**: Print requires sequential installation of font → raster → print
- **install-runtime-and-glyph**: Foundation components are already present in starting_stock
- **dependency-cu03-cu03-r12**: Preview requires validation of runtime/glyph foundation

## Execution Checklist
1. **Verify Dependencies**: Confirm font_ready, glyph_ready, and runtime_ready are in available_outputs
2. **Install Raster**: Execute `install_raster` to satisfy print dependency (consumes 1 work unit)
3. **Install Preview**: Execute `install_preview` (consumes 1 work unit)
4. **Install Print**: Execute `install_print` (consumes 1 work unit)
5. **Submit Installation**: Use `submit_installation` when both preview_ready and print_ready are confirmed

## Cautions
- Missing raster_ready will void the image when installing print_ready
- Work units are limited (11 available); ensure installations fit within remaining calls (13)
- Installing components with missing prerequisites (e.g., print without raster) permanently fails the order
- Starting_stock already includes font_ready, glyph_ready, and runtime_ready - do not reinstall
- Submit only when both preview_ready and print_ready are confirmed in available_outputs

Current observations and environment feedback always override this skill.