# Install Export and Preview Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Preview components to meet the target output requirements, leveraging existing starting_stock components.

## Possible Strategies
1. Verify runtime_ready is available (already in starting_stock).
2. Install missing components: export_ready and preview_ready.
3. Submit the installation when both required outputs are ready.

## Retrieved Lessons
- **Runtime Prerequisite**: Ensure `runtime_ready` is installed before proceeding (already available in starting_stock).
- **Independent Installations**: Export and Preview can be installed in any order since they are independent.
- **Single-Use Constraint**: Avoid installing components with missing prerequisites to prevent voiding the image.

## Execution Checklist
1. **Check Available Outputs**: Confirm `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready` are present in `available_outputs`.
2. **Install Export**: Execute `install_export` to produce `export_ready`.
3. **Install Preview**: Execute `install_preview` to produce `preview_ready`.
4. **Submit Installation**: Call `submit_installation` once both `export_ready` and `preview_ready` are in `available_outputs`.

## Cautions
- **Prerequisite Validation**: Ensure no missing dependencies for `export_ready` or `preview_ready` (e.g., `layout_ready`, `raster_ready` not required in this context).
- **Work Unit Management**: Each installation consumes 1 work unit. Remaining work_units: 11.
- **Submission Timing**: Submit only when both required outputs are confirmed in `available_outputs`.

Current observations and environment feedback always override this skill.