# Export Installation Dependency Chain

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install `export_ready` component when foundational dependencies (font, glyph, runtime, text) are already present in starting_stock and submit the work order.

## Possible Strategies
1. Verify starting_stock contains required dependencies (font_ready, glyph_ready, runtime_ready, text_ready)
2. Install `export_ready` directly since no missing prerequisites
3. Submit installation when `export_ready` is confirmed

## Retrieved Lessons
- **dependency-cu06-cu06-r02**: Requires full sequential dependency chain (runtime → glyph → font → text → layout → pdf → export) but starting_stock only contains first four components
- **sequential-component-installation**: Provides installation order for all components but not required for this task
- **dependency-cu06-cu06-r04**: Demonstrates component installation from existing stock without additional dependencies

## Execution Checklist
1. **Inspect available_outputs** to confirm font_ready/glyph_ready/runtime_ready/text_ready are present
2. **Install export_ready** using `install_export` tool (produces export_ready)
3. **Submit installation** using `submit_installation` when export_ready is confirmed

## Cautions
- Ensure no work units are left during installation (11 available, 1 used for install_export)
- Avoid installing duplicate components (export_ready is the only required output)
- Verify dependencies are met before installation (font, glyph, runtime, text are in starting_stock)
- Submission ends the work order immediately after export_ready is confirmed

Current observations and environment feedback always override this skill.