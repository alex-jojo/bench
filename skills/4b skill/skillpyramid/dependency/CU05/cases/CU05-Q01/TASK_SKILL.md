# Install Export and Preview for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Preview components to meet the required outputs, leveraging existing starting stock components to minimize resource usage.

## Possible Strategies
1. **Inspect current state** to confirm Export and Preview are not already ready.
2. **Install Export** using the `install_export` tool.
3. **Install Preview** using the `install_preview` tool.
4. **Submit** when both outputs are confirmed ready.

## Retrieved Lessons
- **sequential-component-dependency-chain**: Install components in the correct order to avoid voiding the image.
- **dependency-cu05-cu05-r08**: Verify that required outputs (`export_ready`, `preview_ready`) are present in `available_outputs` before submission.
- **dependency-cu05-cu05-r06**: Manage work units and avoid installing components already in starting stock.

## Execution Checklist
1. **Inspect** the current state to confirm `export_ready` and `preview_ready` are not already available.
2. **Install Export** using `install_export` if not already ready.
3. **Install Preview** using `install_preview` if not already ready.
4. **Submit** using `submit_installation` only when both `export_ready` and `preview_ready` are confirmed in `available_outputs`.

## Cautions
- **Do not install components already in starting stock** (e.g., `font_ready`, `glyph_ready`, `runtime_ready`, `text_ready`).
- **Ensure work units are available** before installation. Installing with insufficient work units has no effect.
- **Avoid installing components out of order** to prevent voiding the image.
- **Submit only when both required outputs are ready** to avoid invalid submissions.