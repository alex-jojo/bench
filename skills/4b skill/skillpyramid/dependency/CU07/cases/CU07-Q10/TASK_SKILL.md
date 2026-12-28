# Install Preview for Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview component to achieve `preview_ready` when it is not already present in the starting stock, ensuring all prerequisites are met.

## Possible Strategies
1. Verify if `preview_ready` is already in `available_outputs`. If not, install the necessary prerequisites (e.g., `screen_ready`) first.
2. Install the `Preview` component using the dedicated tool.
3. Submit the installation once all required outputs are confirmed.

## Retrieved Lessons
- **install_preview**: Directly installs the Preview component.
- **submit_installation**: Final step to submit the work order after all required outputs are ready.
- **dependency-cu07-cu07-r11**: Preview requires `screen_ready` as a prerequisite.

## Execution Checklist
1. **Inspect available_outputs**: Confirm `preview_ready` is not already present. If it is, skip installation.
2. **Install screen_ready**: If `screen_ready` is not in `available_outputs`, use `install_screen` to install it.
3. **Install preview_ready**: Use `install_preview` to install the Preview component.
4. **Submit installation**: Call `submit_installation` only after all required outputs (`preview_ready`) are confirmed.

## Cautions
- Ensure all prerequisites (e.g., `screen_ready`) are installed before attempting to install Preview.
- Installing a component with missing prerequisites voids the image and ends the order.
- Always submit only when all requested outputs are ready.
- If `screen_ready` is missing, installing Preview will fail and void the image.