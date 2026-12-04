# Print Component Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component (`print_ready`) by resolving all prerequisite dependencies in a validated sequence, given that `glyph_ready` and `runtime_ready` are already present in starting_stock.

## Possible Strategies
1. Follow the validated sequence from retrieved skill dependency-cu12-cu12-r13: `runtime_ready → glyph_ready → font_ready → text_ready → raster_ready → print_ready`.
2. Reuse existing `runtime_ready` and `glyph_ready` from starting_stock to avoid redundant installations.
3. Install only the missing components (`font`, `text`, `raster`) before attempting `print`.

## Retrieved Lessons
- **dependency-cu12-cu12-r13** confirms that `print_ready` requires sequential installation of `font`, `text`, and `raster` after `runtime` and `glyph`.
- **component-installation-dependency-management** emphasizes verifying prerequisites before installation to avoid irreversible failures.

## Execution Checklist
1. **Verify starting_stock**: Confirm `glyph_ready` and `runtime_ready` are present (as stated in the task).
2. **Install missing prerequisites**:
   - Use `install_font` to achieve `font_ready`.
   - Use `install_text` to achieve `text_ready`.
   - Use `install_raster` to achieve `raster_ready`.
3. **Install Print**: Use `install_print` to achieve `print_ready` after all prerequisites are satisfied.
4. **Submit**: Execute `submit_installation` when `print_ready` is confirmed in `available_outputs`.

## Cautions
- Installing `print` without `font`, `text`, or `raster` will fail (as observed in dependency-cu12-cu12-r06).
- Do not assume components like `font_ready` or `text_ready` are already present; they must be explicitly installed.
- Respect work unit limits (11 available) and call constraints (13 remaining) to avoid exhausting resources prematurely.

Current observations and environment feedback always override this skill.