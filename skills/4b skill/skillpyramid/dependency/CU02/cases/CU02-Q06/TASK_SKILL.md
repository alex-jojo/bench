# Install Export, Preview, and Print

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export, Preview, and Print components to achieve the required outputs (`export_ready`, `preview_ready`, `print_ready`) while respecting resource constraints and dependency rules.

## Possible Strategies
1. **Inspect** the current state to confirm available outputs and remaining resources.
2. **Install** the Export component first, as it is a standalone requirement with no dependencies.
3. **Install** the Preview component next, ensuring no prerequisites are missing.
4. **Install** the Print component last, verifying that all required outputs are ready.
5. **Submit** the work order once all requested outputs are confirmed as ready.

## Retrieved Lessons
- **Component Installation Sequence**: Install components in order, ensuring each installation meets its prerequisites.
- **Resource Management**: Use available work units and release candidates efficiently to avoid voiding the image.
- **Dependency Chains**: Install only missing components needed for the target output; avoid redundant or invalid installations.

## Execution Checklist
1. **Inspect** the current state to confirm available outputs (`font_ready`, `glyph_ready`, `runtime_ready`) and remaining resources (`release_candidates=1`, `work_units=11`).
2. **Install** `install_export` to produce `export_ready`.
3. **Install** `install_preview` to produce `preview_ready`.
4. **Install** `install_print` to produce `print_ready`.
5. **Submit** using `submit_installation` once all required outputs are confirmed as ready.

## Cautions
- **Resource Constraints**: Only one release candidate is available, so install each component sequentially without exceeding the limit.
- **Prerequisite Checks**: Ensure no component is installed without its required prerequisites (e.g., `runtime_ready` for `install_print`).
- **Single-Use Rule**: Avoid installing components that are already ready or lack prerequisites, as this voids the image.
- **Submission Timing**: Submit only when all requested outputs (`export_ready`, `preview_ready`, `print_ready`) are confirmed as ready in `available_outputs`.

Current observations and environment feedback always override this skill.