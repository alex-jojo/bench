# Preview and Print Installation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Component installation for a workstation requiring preview_ready and print_ready outputs, leveraging preloaded dependencies.

## Possible Strategies
Follow a prerequisite validation workflow to ensure all dependencies are met before installing target components, reusing existing outputs to minimize redundant installations.

## Retrieved Lessons
- **Component Installation Prerequisite Chain Pattern**: Ensures valid execution sequences by validating prerequisites before installation.
- **Preview Installation Prerequisite Check**: Highlights potential dependencies like layout_ready for preview installation.
- **Component Installation Prerequisite Chain Management**: Emphasizes ordered installation and reuse of existing outputs.

## Execution Checklist
1. **Inspect** available outputs to confirm current state (font_ready, glyph_ready, raster_ready, runtime_ready, screen_ready, text_ready are already present).
2. **Install layout_ready** if missing (based on dependency checks; layout is not in starting_stock and may be required for preview).
3. **Install preview_ready** using `install_preview` (ensuring layout is installed first if required).
4. **Install print_ready** using `install_print` (no known prerequisites in this context).
5. **Submit** using `submit_installation` when both preview_ready and print_ready are confirmed in available_outputs.

## Cautions
- Installing components with unmet prerequisites voids the image permanently.
- Each installation consumes 1 work unit (11 available).
- Avoid redundant installations of already-ready components (e.g., font_ready, glyph_ready).
- Layout_ready may be a hidden prerequisite for preview_ready based on prior failures; install it if not present.

Current observations and environment feedback always override this skill.