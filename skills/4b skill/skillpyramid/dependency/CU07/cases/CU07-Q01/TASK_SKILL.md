# Install Export and Preview

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Preview components to achieve the required outputs, leveraging existing pre-supplied components and following installation rules.

## Possible Strategies
1. Inspect the current available outputs to confirm Export and Preview are not already ready.
2. Install Export component if not already present.
3. Install Preview component if not already present.
4. Submit the workstation once both components are ready.

## Retrieved Lessons
- **dependency-cu07-cu07-r11**: Install Preview after ensuring runtime and other prerequisites are met.
- **dependency-cu07-cu07-r02**: Follow a standardized sequence for component installation.

## Execution Checklist
1. **Inspect** to verify Export and Preview are not already ready.
2. **Install Export** if not present (produces `export_ready`).
3. **Install Preview** if not present (produces `preview_ready`).
4. **Submit** once both `export_ready` and `preview_ready` are confirmed in `available_outputs`.

## Cautions
- Do not install components already ready, as it voids the image.
- Ensure all prerequisites for Preview are met (e.g., `runtime_ready` is already present).
- Submit only when both required outputs are confirmed ready.
- If installation fails due to missing prerequisites, void the image and restart the order.