# Install Preview for Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview component to achieve the required output `preview_ready` when it is not already present in the starting stock.

## Possible Strategies
- Check the current available outputs to confirm `preview_ready` is not already installed.
- Install the `preview_ready` component directly since it is not in the starting stock and no additional dependencies are required beyond the pre-installed components.
- Submit the installation once `preview_ready` is confirmed as installed.

## Retrieved Lessons
- **installation-sequence-with-dependency-constraints**: Ensures components are installed in the correct order, though `preview_ready` does not require additional dependencies beyond the pre-installed `layout_ready`.
- **dependency-cu02-cu02-r11**: Targets `preview_ready` directly, leveraging the pre-installed `layout_ready` as a prerequisite.

## Execution Checklist
1. **Inspect** the current available outputs to confirm `preview_ready` is not already installed.
2. **Install** the `preview_ready` component using the `install_preview` action.
3. **Submit** the installation using the `submit_installation` action once `preview_ready` is confirmed as installed.

## Cautions
- Ensure `preview_ready` is not already installed before attempting installation, as reinstalling a ready component voids the image.
- Only use the `install_preview` action for this task, as other components are already ready.
- Confirm `layout_ready` is present (as it is in the starting stock) to satisfy any implicit dependency requirements.
- Submit immediately after installation to complete the work order.