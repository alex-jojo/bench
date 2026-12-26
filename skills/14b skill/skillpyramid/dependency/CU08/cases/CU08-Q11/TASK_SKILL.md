# Preview and Print Installation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components on a workstation with preloaded dependencies (font, glyph, layout, raster, runtime, screen, text) while minimizing resource usage and avoiding image voiding.

## Possible Strategies
1. Use the `inspect` tool to verify current state of available outputs
2. Install Preview component if not already ready
3. Install Print component if not already ready
4. Confirm both required outputs are ready
5. Submit completed work order

## Retrieved Lessons
- **component-installation-hierarchical-dependency-workflow**: Emphasizes sequential dependency verification to avoid image voiding. Always check for prerequisites before installation.
- **dependency-cu08-cu08-r04**: Highlights importance of checking preloaded components (font_ready, glyph_ready, etc.) that are already present in starting_stock.
- **component-installation-prerequisite-dependencies**: Reinforces need to verify installation order and resource constraints before proceeding.

## Execution Checklist
1. **Inspect** available_outputs to confirm current state (already contains font_ready, glyph_ready, layout_ready, raster_ready, runtime_ready, screen_ready, text_ready)
2. **Install Preview** component using `install_preview` if preview_ready is not in available_outputs
3. **Install Print** component using `install_print` if print_ready is not in available_outputs
4. **Verify** both preview_ready AND print_ready are present in available_outputs
5. **Submit** work order using `submit_installation` when both required outputs are achieved

## Cautions
- Avoid installing components that are already present in starting_stock (e.g., font, glyph, layout, etc.)
- Ensure work_units are sufficient before installation attempts (current work_units = 11)
- Do not install components with unmet prerequisites (use `inspect` to verify dependencies)
- Submit only when both required outputs (preview_ready AND print_ready) are explicitly ready
- Each installation attempt consumes 1 work unit and 1 remaining call

Current observations and environment feedback always override this skill.