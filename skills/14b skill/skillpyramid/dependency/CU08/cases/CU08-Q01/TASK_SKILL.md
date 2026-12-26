# Export and Preview Installation with Dependency Verification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Preview components on a workstation with existing font, glyph, runtime, and text readiness, while respecting dependency constraints and resource limits.

## Possible Strategies
Verify required outputs are missing, install dependencies in sequence, and submit when both export_ready and preview_ready are achieved without voiding the image.

## Retrieved Lessons
- **component-installation-hierarchical-dependency-workflow**: Enforces strict dependency verification to prevent image voiding by ensuring components are installed in the correct order.
- **dependency-cu08-cu08-r04**: Confirms font and glyph prerequisites are already satisfied from the starting_stock.
- **component-installation-prerequisite-dependencies**: Validates sequential installation approach by ensuring dependencies are met before installing target components.

## Execution Checklist
1. **Confirm missing outputs**: Verify that `export_ready` and `preview_ready` are not already present in `available_outputs`.
2. **Install Export component**: Execute `install_export` to produce `export_ready`. This requires `runtime_ready`, which is already present in starting_stock.
3. **Install Preview component**: Execute `install_preview` to produce `preview_ready`. This requires `font_ready` and `glyph_ready`, both of which are already present in starting_stock.
4. **Submit when ready**: Use `submit_installation` only after both `export_ready` and `preview_ready` are explicitly present in `available_outputs`.

## Cautions
- Avoid installing components that are already present in starting_stock (e.g., `font_ready`, `glyph_ready`, `runtime_ready`, `text_ready`).
- Ensure work_units are sufficient for installation attempts (11 available units allow for 2 installations and submission).
- Do not install components with unmet prerequisites (e.g., `install_pdf` requires untested dependencies like `layout_ready`).
- Submit only when both required outputs (`export_ready` and `preview_ready`) are explicitly ready to avoid unnecessary work unit consumption and irreversible failures.

Current observations and environment feedback always override this skill.