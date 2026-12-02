# Print Ready Installation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to achieve `print_ready` output when the workstation requires it, leveraging existing dependencies from starting_stock.

## Possible Strategies
1. Verify `print_ready` is not already available in `available_outputs`
2. Confirm prerequisite dependencies from starting_stock are present
3. Install `print_ready` using the dedicated installation tool
4. Submit the completed installation when all requirements are met

## Retrieved Lessons
- **dependency-cu08-cu08-r14**: Requires `layout_ready` after establishing `text_ready` for `print_ready`
- **runtime-glyph-font-text-installation**: Validated sequence for text-related dependencies
- **dependency-cu08-cu08-r03**: Confirms `font_ready` is already in starting_stock
- **dependency-cu08-cu08-r13**: Demonstrates sequential installation pattern for print readiness

## Execution Checklist
1. **Inspect available_outputs**: Confirm `print_ready` is not present
2. **Verify dependencies**:
   - Check `layout_ready` is available (from starting_stock)
   - Confirm `text_ready` is available (from starting_stock)
3. **Install Print component**:
   - Execute `install_print` to produce `print_ready`
4. **Submit installation**:
   - Use `submit_installation` when all required outputs are ready

## Cautions
- Do not install `print_ready` if `layout_ready` is missing (already present in starting_stock)
- Avoid redundant installations of existing components (font_ready, glyph_ready, etc.)
- Ensure sufficient work_units (11 remaining) before installation
- Verify no missing prerequisites from starting_stock
- Submit only when all requested outputs (`print_ready`) are ready

Current observations and environment feedback always override this skill.