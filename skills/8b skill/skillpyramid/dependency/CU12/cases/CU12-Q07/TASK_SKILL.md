# Install Export and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Print components on a workstation with prerequisite dependency management to avoid voiding the image, then submit when both target outputs are ready.

## Possible Strategies
Install required components in prerequisite order to avoid image voidance. Start with foundational components like runtime and glyph, then proceed to export and print.

## Retrieved Lessons
- **Glyph Prerequisite**: Installing `glyph_ready` requires `runtime_ready` (from dependency-cu12-cu12-r14).
- **Print Dependency**: `print_ready` requires `preview_ready` and `glyph_ready` (from dependency-cu12-cu12-r14).
- **Export Sequence**: `export_ready` depends on sequential installations including `glyph_ready` (from dependency-cu12-cu12-r01).
- **Resource Management**: Use 11 work units efficiently to avoid exceeding limits.

## Execution Checklist
1. **Check Initial State**: Confirm no components are ready via `inspect`.
2. **Install Runtime**: Execute `install_runtime` to produce `runtime_ready`.
3. **Install Glyph**: Use `install_glyph` after `runtime_ready` is confirmed.
4. **Install Preview**: Execute `install_preview` to satisfy `print_ready` prerequisites.
5. **Install Export**: Use `install_export` to produce `export_ready`.
6. **Install Print**: Execute `install_print` after `preview_ready` and `glyph_ready` are confirmed.
7. **Submit Installation**: Call `submit_installation` when both `export_ready` and `print_ready` are in `available_outputs`.

## Cautions
- **Prerequisite Checks**: Installing components without confirming prerequisites voids the image. Always verify `available_outputs` before installation.
- **Resource Limits**: Use 11 work units carefully; each installation consumes 1 unit.
- **No Redundant Installs**: Avoid reinstalling components already in `available_outputs`.
- **Submission Validity**: Submit only when both `export_ready` and `print_ready` are explicitly present in `available_outputs`.

Current observations and environment feedback always override this skill.