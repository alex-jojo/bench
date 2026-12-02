# Install Export and Preview for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Preview components to meet the required outputs, ensuring no prerequisites are missing and resources are used efficiently.

## Possible Strategies
1. **Inspect the current state** to confirm Export and Preview are not already ready.
2. **Install Export** if not present, as it is required for the target.
3. **Install Preview** if not present, as it is required for the target.
4. **Submit** once both components are ready.

## Retrieved Lessons
- **Sequential installation**: Follow the order of component dependencies (e.g., install Export first if it depends on runtime_ready, as observed in similar tasks).
- **Pre-installed components**: Avoid reinstalling components already in starting_stock (e.g., font_ready, glyph_ready, runtime_ready, text_ready).

## Execution Checklist
1. **Inspect** the available_outputs to confirm `export_ready` and `preview_ready` are not present.
2. **Install Export** using `install_export` if not already ready.
3. **Install Preview** using `install_preview` if not already ready.
4. **Submit** using `submit_installation` only when both `export_ready` and `preview_ready` are explicitly in `available_outputs`.

## Cautions
- **Avoid reinstalling**: Do not install components already in `starting_stock` (e.g., `font_ready`, `glyph_ready`) as it voids the image.
- **Resource management**: Use work units efficiently, as installations consume them.
- **Dependency order**: If Export depends on `runtime_ready` (already present), install it first. If Preview has hidden dependencies, ensure all prerequisites are met before installation.
- **Single-use rule**: Installing a component with missing prerequisites voids the image. Always verify prerequisites are met.

Current observations and environment feedback always override this skill.