# Install Export with Prerequisite Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export component to produce `export_ready` while validating that no prerequisites are missing based on starting_stock and component dependencies.

## Possible Strategies
1. **Inspect Available Outputs**: Confirm that all required prerequisites for `export_ready` are present in `available_outputs`.
2. **Install Export**: Execute the `install_export` tool to produce `export_ready`.
3. **Submit Installation**: Finalize the work order once `export_ready` is confirmed in `available_outputs`.

## Retrieved Lessons
- **Prerequisite Validation**: Use `inspect` to verify that no dependencies for `export_ready` are missing (e.g., ensure `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready` are present).
- **Single-Use Rule**: Installing `export_ready` with missing prerequisites voids the image and ends the order.
- **Direct Installation**: Since `export_ready` is the explicit target output, no intermediate components are required beyond those already in `starting_stock`.

## Execution Checklist
- **Check Prerequisites**: Use `inspect` to confirm `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready` are in `available_outputs`.
- **Install Export**: Execute `install_export` to produce `export_ready`.
- **Submit Installation**: Use `submit_installation` when `export_ready` is confirmed in `available_outputs`.

## Cautions
- **Missing Prerequisites**: If any dependencies (e.g., `font_ready`) are missing, installation will fail and the image will be void.
- **No Redundant Steps**: Only install `export_ready` as it is the explicitly required output.
- **Work Unit Limit**: Ensure sufficient work units (11 available) to complete installation and submission.

Current observations and environment feedback always override this skill.