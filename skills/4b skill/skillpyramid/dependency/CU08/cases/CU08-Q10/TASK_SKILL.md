# Install Preview for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview component to achieve the required output `preview_ready` within the constraints of the work order.

## Possible Strategies
1. **Inspect the current state** to confirm `preview_ready` is not already available.
2. **Install the Preview component** using the `install_preview` tool if it is not ready.
3. **Submit the workstation** once `preview_ready` is confirmed.

## Retrieved Lessons
- **install-single-component**: Install the Preview component directly without prior dependencies, as it is the only required output.
- **dependency-based-installation-sequence**: Ensure no unnecessary installations are performed, as Preview does not require prior components per the starting stock.

## Execution Checklist
1. **Inspect** the available_outputs to confirm `preview_ready` is not present.
2. **Install Preview** using `install_preview` if the inspection confirms it is missing.
3. **Submit** the workstation using `submit_installation` once `preview_ready` is marked as ready.

## Cautions
- **Avoid installing already-ready components** to prevent voiding the image.
- **Always inspect before installing** to ensure no prerequisites are missing.
- **Submit only when all requested outputs are ready** to comply with the work order rules.