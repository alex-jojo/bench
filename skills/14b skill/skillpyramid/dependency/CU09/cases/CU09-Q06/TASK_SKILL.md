# Export, Preview, and Print Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export, Preview, and Print components on a workstation with minimal calls, leveraging preloaded font, glyph, and runtime dependencies.

## Possible Strategies
1. **Inspect** initial state to confirm starting_stock contains font, glyph, and runtime.
2. **Install Export** first, as it may only require runtime (already available).
3. **Install Preview** next, ensuring its prerequisites (e.g., layout or raster) are installed if missing.
4. **Install Print** last, verifying its prerequisites are met.
5. **Submit** when all required outputs are ready.

## Retrieved Lessons
- **component-installation-prerequisite-management**: Ensures proper sequencing to avoid image voiding by validating dependencies before installation.
- **dependency-cu09-cu09-r06**: Highlights the need to validate prerequisites (e.g., Print requires untested dependencies) before attempting installation.
- **dependency-cu09-cu09-r12**: Confirms Preview installation requires additional prerequisites beyond font, glyph, and runtime (e.g., layout or raster).

## Execution Checklist
1. **Inspect** available_outputs to confirm font_ready, glyph_ready, runtime_ready are present.
2. **Install Export** using `install_export` (assumes runtime_ready is sufficient).
3. **Install Preview** using `install_preview` (if it fails, install missing prerequisites like layout or raster first).
4. **Install Print** using `install_print` (if it fails, identify and install missing prerequisites).
5. **Inspect** again to confirm export_ready, preview_ready, and print_ready are all present.
6. **Submit** using `submit_installation` when all required outputs are ready.

## Cautions
- Installing components with unmet dependencies (e.g., Print) will void the image irreversibly.
- Always use `inspect` to validate prerequisites before installing components.
- If Preview or Print installation fails, identify and install missing prerequisites before retrying.
- Reuse existing outputs (font, glyph, runtime) to conserve work units and avoid redundant installations.

Current observations and environment feedback always override this skill.