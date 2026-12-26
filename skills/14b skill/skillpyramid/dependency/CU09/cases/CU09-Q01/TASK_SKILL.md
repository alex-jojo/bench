# Export and Preview Installation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Preview components on a workstation when they are not present in the initial configuration, ensuring all prerequisites are met and work units are conserved.

## Possible Strategies
1. **Inspect** the current available outputs and resources to identify missing prerequisites.
2. **Install Export** if not already ready, ensuring its dependencies (likely runtime_ready) are met.
3. **Install Preview** only after confirming its prerequisites (possibly layout_ready or other components) are available.
4. **Submit** when both export_ready and preview_ready are confirmed.

## Retrieved Lessons
- **component-installation-prerequisite-management**: Emphasizes checking for prerequisites before installation to avoid irreversible image voiding.
- **dependency-cu09-cu09-r12**: Highlights the need to validate Preview installation prerequisites, as previous attempts failed due to missing dependencies.
- **dependency-cu09-cu09-r04**: Demonstrates verification patterns for font_ready, which required runtime_ready to be already present.

## Execution Checklist
1. **Inspect** the current `available_outputs` and `remaining_resources` to confirm which components are already ready (font_ready, glyph_ready, runtime_ready, text_ready) and identify missing ones (export_ready, preview_ready).
2. **Install Export** using `install_export` if `export_ready` is not already present. This likely requires `runtime_ready`, which is already available.
3. **Install Layout** (if required) using `install_layout` before attempting `install_preview`, as previous attempts to install Preview failed due to unmet prerequisites.
4. **Install Preview** using `install_preview` once all prerequisites are confirmed in `available_outputs`.
5. **Submit** using `submit_installation` only when both `export_ready` and `preview_ready` are confirmed in `available_outputs`.

## Cautions
- **Avoid installing components already present in starting_stock** (e.g., font_ready, glyph_ready, runtime_ready, text_ready) to conserve work units.
- **Ensure all prerequisites are validated** before installing Export or Preview, as installing without them voids the image.
- **Account for work_units consumption** during installation attempts to avoid exhausting resources prematurely.
- **Reorder independent installations** if needed, but always resolve prerequisite dependencies first.

Current observations and environment feedback always override this skill.