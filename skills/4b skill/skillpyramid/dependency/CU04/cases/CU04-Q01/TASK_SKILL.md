# Install Export and Preview Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Preview components on a workstation to meet the required outputs, leveraging existing installed components to minimize calls.

## Possible Strategies
1. **Inspect current state**: Verify which components are already ready using the `inspect` tool.
2. **Install missing components**: Install Export and Preview in sequence if they are not already ready.
3. **Submit when complete**: Confirm both `export_ready` and `preview_ready` are available before submitting.

## Retrieved Lessons
- **Sequential installation**: Follow the order of component installations to ensure dependencies are met (sequential-component-installation-pattern).
- **Dependency checks**: Install only missing components and avoid voiding the image by ensuring prerequisites are met (sequential-component-installation).

## Execution Checklist
1. **Inspect the current state**:
   - Use `inspect` to confirm available outputs and remaining resources.
   - Verify that `export_ready` and `preview_ready` are not already available.

2. **Install Export component**:
   - If `export_ready` is not available, execute `install_export`.
   - Confirm `export_ready` is added to available outputs.

3. **Install Preview component**:
   - If `preview_ready` is not available, execute `install_preview`.
   - Confirm `preview_ready` is added to available outputs.

4. **Submit installation**:
   - Only submit when both `export_ready` and `preview_ready` are confirmed as available.
   - Use `submit_installation` to finalize the work order.

## Cautions
- **Avoid redundant installations**: Do not install components that are already ready (e.g., `font_ready`, `glyph_ready`, `runtime_ready`, `text_ready`).
- **Check prerequisites**: Ensure no missing prerequisites exist before installing Preview, as missing dependencies may void the image.
- **Submit only when ready**: Do not submit until both required outputs are confirmed as ready.
- **Work unit constraints**: Monitor remaining work units to avoid exceeding limits during installations.

Current observations and environment feedback always override this skill.