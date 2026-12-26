# Export and Print Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Print components on a workstation with preloaded dependencies while minimizing resource use.

## Possible Strategies
Install only required components in dependency-compliant order, verify readiness, and submit immediately upon completion.

## Retrieved Lessons
- **Sequential Component Installation Pattern**: Install components in a sequence that respects prerequisites, reusing existing outputs to avoid redundant work.
- **Immediate Submission After Readiness**: Submit the work image as soon as the required outputs are confirmed to avoid unnecessary installations.
- **Prerequisite Awareness**: Verify dependencies for components beyond the initial `runtime_ready` before installation to prevent failures.

## Execution Checklist
1. **Verify Starting Stock**: Confirm that `font_ready`, `glyph_ready`, `layout_ready`, `pdf_ready`, `raster_ready`, and `runtime_ready` are already present in `available_outputs` as per the initial observation.
2. **Install Export Component**: If `export_ready` is not in `available_outputs`, execute `install_export` to produce it. This consumes 1 work unit and 1 call.
3. **Install Print Component**: If `print_ready` is not in `available_outputs`, execute `install_print` to produce it. This consumes 1 work unit and 1 call.
4. **Confirm Readiness**: Use `inspect` to verify that both `export_ready` and `print_ready` are present in `available_outputs`.
5. **Submit Installation**: Execute `submit_installation` to finalize the work order. This action consumes no work units or calls.

## Cautions
- Avoid installing components already present in `starting_stock` (e.g., `font_ready`, `runtime_ready`).
- Ensure no dependencies are missing for `export_ready` or `print_ready`. If a prerequisite is unmet, use `inspect` to identify it before proceeding.
- Submit only when both `export_ready` and `print_ready` are confirmed in `available_outputs` to prevent voiding the image.

Current observations and environment feedback always override this skill.