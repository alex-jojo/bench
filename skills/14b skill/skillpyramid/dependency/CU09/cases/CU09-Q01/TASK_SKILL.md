# Export and Preview Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Preview components on a workstation with minimal calls when font, glyph, runtime, and text are already present.

## Possible Strategies
1. Verify required outputs (export_ready and preview_ready) are missing.
2. Install layout_ready as a prerequisite for preview_ready.
3. Install export_ready and preview_ready in sequence.
4. Submit immediately after both are ready.

## Retrieved Lessons
- From "sequential-component-installation-pattern": Verify prerequisites through inspection before installation.
- From "dependency-cu09-cu09-r12": Preview requires layout_ready to be installed first.
- From "dependency-cu09-cu09-r08": Submit immediately after required outputs are ready to avoid unnecessary work.

## Execution Checklist
1. **Inspect** available_outputs to confirm font_ready, glyph_ready, runtime_ready, and text_ready are present (as per starting_stock).
2. **Check** if layout_ready is present. If not, install it (consumes 1 work unit and 1 call).
3. **Install** preview_ready (requires layout_ready to be present; consumes 1 work unit and 1 call).
4. **Install** export_ready (no explicit prerequisites; consumes 1 work unit and 1 call).
5. **Submit** when both export_ready and preview_ready are in available_outputs (uses zero work units).

## Cautions
- Avoid installing components already present in starting_stock (font, glyph, runtime, text).
- Verify layout_ready is installed before preview_ready to prevent voiding the image.
- Respect work_unit limits (11 available) and remaining_calls (13).
- Do not install extraneous components like print_ready or raster_ready unless required.

Current observations and environment feedback always override this skill.