# Preview and Print Installation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components to meet the workstation delivery requirement, leveraging existing font/glyph/runtime components from starting_stock.

## Possible Strategies
1. Use the shared runtime-glyph sequence as a foundation (already present in starting_stock).
2. Install missing components in dependency order: text → layout → raster → print.
3. Attempt Preview installation after ensuring all prerequisites are met.
4. Submit when both preview_ready and print_ready are available.

## Retrieved Lessons
- **Runtime-Glyph Sequence**: Must be completed first (already in starting_stock).
- **Print Dependency Chain**: Requires text, layout, raster before print (from dependency-cu07-cu07-r13).
- **Preview Prerequisites**: Unknown dependencies exist (from dependency-cu07-cu07-r06), but installation must be attempted.

## Execution Checklist
1. **Verify Starting Stock**: Confirm font_ready, glyph_ready, runtime_ready are present.
2. **Install Text**: Use `install_text` after verifying font_ready is available.
3. **Install Layout**: Use `install_layout` after text_ready is available.
4. **Install Raster**: Use `install_raster` after layout_ready is available.
5. **Install Print**: Use `install_print` after raster_ready is available.
6. **Install Preview**: Use `install_preview` with caution due to unresolved prerequisites.
7. **Submit Installation**: Use `submit_installation` when both preview_ready and print_ready are in available_outputs.

## Cautions
- Installing components with missing prerequisites voids the image. Verify each step before proceeding.
- Work units are limited (11 available). Prioritize critical components (print_ready) first.
- Preview installation may fail due to unlisted dependencies. Attempt it only after all other components are installed.
- Do not reorder steps; dependencies must be fulfilled in sequence (runtime → glyph → text → layout → raster → print).

Current observations and environment feedback always override this skill.