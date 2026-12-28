# Install Export for Target Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export component to achieve the target output of `export_ready`, ensuring no invalid installations or missing prerequisites.

## Possible Strategies
1. **Inspect current available outputs** to confirm `export_ready` is not already present.
2. **Install the Export component** using the dedicated `install_export` tool if it is missing.
3. **Submit the workstation** once `export_ready` is confirmed as the only requested output.

## Retrieved Lessons
- **sequential-component-dependency-chain**: Install components in a validated order to avoid voiding the image. While this skill focuses on a single component, the principle of verifying prerequisites applies here.
- **dependency-cu05-cu05-r07**: Confirm that no unnecessary components are installed and that the sequence adheres to the "single-use" rule.
- **dependency-cu05-cu05-r09**: Verify that the final submission occurs only after all required outputs are confirmed.

## Execution Checklist
1. **Inspect the current state** of the workstation using `inspect` to confirm `export_ready` is not already available.
2. **Install the Export component** using `install_export` if it is not present in `available_outputs`.
3. **Submit the workstation** via `submit_installation` once `export_ready` is confirmed as the only requested output.

## Cautions
- **Avoid installing components already present** in `starting_stock` (e.g., `font_ready`, `glyph_ready`, `runtime_ready`, `text_ready`).
- **Ensure no prerequisites are missing** before installing `export_ready`. While the task does not explicitly require dependencies, the "single-use" rule prohibits installing a component with missing prerequisites.
- **Submit only when all required outputs are confirmed**. Submitting prematurely may void the image if `export_ready` is not fully achieved.
- **Do not re-install components** that are already ready, as this voids the image and ends the order.

Current observations and environment feedback always override this skill.