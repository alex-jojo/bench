# Install Preview and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components to meet the target output of preview_ready AND print_ready, leveraging existing base components from starting_stock.

## Possible Strategies
1. Confirm base components (font_ready, glyph_ready, raster_ready, runtime_ready, screen_ready, text_ready) are available from starting_stock
2. Install Preview component (install_preview) to produce preview_ready
3. Install Print component (install_print) to produce print_ready
4. Submit installation when both required outputs are achieved

## Retrieved Lessons
- Use sequential installation for components requiring foundational prerequisites (runtime → glyph → font → text)
- Validate component readiness before installation to avoid voiding the image
- Consume work units efficiently while respecting installation order constraints

## Execution Checklist
- **Check starting_stock**: Confirm font_ready, glyph_ready, raster_ready, runtime_ready, screen_ready, text_ready are in available_outputs
- **Install Preview**: Execute `install_preview` to produce preview_ready (consumes 1 work unit)
- **Install Print**: Execute `install_print` to produce print_ready (consumes 1 work unit)
- **Submit Installation**: Use `submit_installation` when both preview_ready and print_ready are in available_outputs

## Cautions
- Do not install duplicate components (already present in starting_stock)
- Ensure no missing prerequisites for install_preview/install_print
- Work units are limited (11 available); prioritize critical components first
- Installation order matters: voids image if components are installed out of sequence

Current observations and environment feedback always override this skill.