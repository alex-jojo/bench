# Preview and Print Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview and Print components on a workstation when they are missing from the starting stock, leveraging existing components to avoid redundant installations.

## Possible Strategies
Install only the explicitly required Preview and Print components, verifying readiness through inspection before submission. Reuse existing components from starting_stock to avoid wasting work units.

## Retrieved Lessons
- **dependency-cu04-cu04-r13**: Print component installation requires prerequisite validation through the shared dependency chain process, but this task's starting_stock already includes likely dependencies (e.g., raster_ready).
- **dependency-cu04-cu04-r14**: Print installation may require prerequisites like raster, export, or pdf, but these are already satisfied in the starting_stock.
- **dependency-cu04-cu04-r15**: Raster installation dependencies are managed via shared process, but raster is already ready in starting_stock.

## Execution Checklist
1. **Inspect** to confirm available_outputs and remaining resources.
2. **Install Preview** component using `install_preview` if not already ready.
3. **Install Print** component using `install_print` if not already ready.
4. **Submit** via `submit_installation` only when both `preview_ready` and `print_ready` are confirmed in available_outputs.

## Cautions
- Verify no hidden dependencies exist for Preview/Print components (e.g., export_ready).
- Avoid installing components already present in starting_stock (e.g., font_ready, glyph_ready).
- Monitor work_units consumption (2 units required for both installations).
- Do not exceed remaining_calls limit (13 available).

Current observations and environment feedback always override this skill.