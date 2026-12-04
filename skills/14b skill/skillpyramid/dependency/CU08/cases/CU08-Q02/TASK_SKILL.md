# Export Installation with Prerequisite Validation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export component (`export_ready`) while ensuring all prerequisites are met to avoid irreversible image voiding.

## Possible Strategies
1. **Prerequisite Validation**: Use the `inspect` tool to confirm existing outputs and identify missing dependencies.
2. **Sequential Dependency Management**: Install only the components required for `export_ready`, prioritizing validated prerequisites.
3. **Target-Focused Installation**: Avoid redundant installations of unrelated components (e.g., `font_ready`, `text_ready`).

## Retrieved Lessons
- **prerequisite-validation-sequential-dependency-management**: Validate dependencies before installation to prevent image voiding. Example: If `layout_ready` is a prerequisite for `export_ready`, it must be installed first.
- **component-installation-prerequisite-management**: Delegates to shared validation processes to ensure sequential dependencies are resolved.
- **dependency-cu08-cu08-r02**: Specific Export dependency validation workflow. Example: Installing `export_ready` may fail if `layout_ready` is missing, even if other components like `font_ready` are present.

## Execution Checklist
1. **Inspect** the current image to confirm available outputs (`font_ready`, `glyph_ready`, `runtime_ready`, `text_ready`) and check if `layout_ready` is present.
   - If `layout_ready` is missing, install it using `install_layout`.
2. **Install Export** using `install_export` only after confirming all prerequisites are met.
3. **Submit** when `export_ready` is explicitly listed in `available_outputs`.

## Cautions
- **Hidden Dependencies**: Assume `layout_ready` might be a prerequisite for `export_ready` (based on prior failures), even if not explicitly documented.
- **Redundant Installations**: Avoid installing components like `font_ready` or `text_ready` unless required for downstream outputs.
- **Resource Constraints**: Ensure sufficient work units remain after prerequisite installations (current `work_units` = 11).

Current observations and environment feedback always override this skill.