# Print Readiness Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the `print_ready` component and submit the work order when all required outputs are installed, using shared prerequisite validation logic.

## Possible Strategies
Install the `print_ready` component directly using the `install_print` tool, as the starting_stock already includes necessary components (font_ready, glyph_ready, raster_ready, runtime_ready). Validate prerequisites explicitly to avoid irreversible failures.

## Retrieved Lessons
- **component-installation-sequence-print-readiness**: Use prerequisite validation before installing `print_ready`.
- **dependency-cu03-cu03-r05**: Directly install required components with validation when no intermediate steps are needed.

## Execution Checklist
1. **Inspect Available Outputs**: Confirm `font_ready`, `glyph_ready`, `raster_ready`, and `runtime_ready` are in `available_outputs` via `inspect`.
2. **Install Print Component**: Execute `install_print` to produce `print_ready`.
3. **Submit Installation**: Use `submit_installation` once `print_ready` is confirmed in `available_outputs`.

## Cautions
- Installing `print_ready` with missing prerequisites voids the image. Verify all dependencies are present before installation.
- Ensure no redundant installations of unrelated components (e.g., `export`, `preview`) to avoid irreversible failures.
- Submit only when `print_ready` is explicitly in `available_outputs`.

Current observations and environment feedback always override this skill.