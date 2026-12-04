# Install Missing Components for Export, Preview, and Print

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install missing components (Preview and Print) when Export is already ready in a workstation, while respecting single-use installation constraints and dependencies.

## Possible Strategies
1. Verify required outputs against starting_stock.
2. Install only missing components in a sequence that satisfies dependencies.
3. Submit when all required outputs are ready.

## Retrieved Lessons
- **component-installation-sequencing-with-prerequisite-validation**: Suggests validating component readiness before installation to avoid voiding the image.
- **dependency-cu07-cu07-r02**: Indicates Preview may have dependencies requiring verification (e.g., `layout_ready` is confirmed as a prerequisite for `export_ready`, implying similar checks for `preview_ready`).
- **dependency-cu07-cu07-r11**: Shows that `preview_ready` requires prior installation of `screen_ready`, which may not be present in the starting_stock.

## Execution Checklist
1. **Inspect** the current image to confirm `export_ready` is already present and identify missing components (`preview_ready`, `print_ready`, and potentially `screen_ready`).
2. **Install `screen_ready`** if it is not already in `available_outputs` (based on dependency evidence from `dependency-cu07-cu07-r11`).
3. **Install `preview_ready`** using `install_preview` after ensuring `screen_ready` is present.
4. **Install `print_ready`** using `install_print` if it is not already in `available_outputs`.
5. **Submit** using `submit_installation` when all required outputs (`export_ready`, `preview_ready`, `print_ready`) are confirmed in `available_outputs`.

## Cautions
- Avoid reinstalling components already present in `available_outputs` (e.g., `export_ready`) to prevent image voiding.
- Verify dependencies for `preview_ready` (e.g., `screen_ready`) before installation to avoid errors.
- Respect work unit limits (11 available) and remaining calls (13) to ensure sufficient resources for installation and submission.
- If `screen_ready` is not explicitly required for `preview_ready`, skip it to conserve resources, but this may risk voiding the image if dependencies are unmet.

Current observations and environment feedback always override this skill.