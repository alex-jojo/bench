# Export and Print Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Print components on a workstation with no pre-installed outputs, ensuring all dependencies are satisfied before submission.

## Possible Strategies
Install Export directly since it has no documented dependencies. For Print, follow a verified sequence of prerequisites (Runtime → Glyph → Font → Text → Raster) before installing Print, as documented in dependency-cu12-cu12-r13.

## Retrieved Lessons
- component-installation-dependency-management: Emphasizes verifying prerequisites before installation to avoid irreversible failures.
- dependency-cu12-cu12-r13: Confirms Print requires a specific sequence of dependencies (Runtime, Glyph, Font, Text, Raster) to be installed first.

## Execution Checklist
1. **Install Export**: Use `install_export` to produce `export_ready` (no prerequisites required).
2. **Verify Print dependencies**: Use `inspect` to confirm `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, and `raster_ready` are not already present.
3. **Install Print prerequisites in sequence**:
   - `install_runtime` → `install_glyph` → `install_font` → `install_text` → `install_raster`
4. **Install Print**: Use `install_print` after all prerequisites are confirmed in `available_outputs`.
5. **Submit**: Use `submit_installation` only when both `export_ready` and `print_ready` are explicitly present in `available_outputs`.

## Cautions
- Never install Print without first installing its prerequisites (Runtime, Glyph, Font, Text, Raster), as this would void the image.
- Avoid redundant installations of components already present in `available_outputs`.
- Submit only when both required outputs (`export_ready` and `print_ready`) are explicitly confirmed.

Current observations and environment feedback always override this skill.