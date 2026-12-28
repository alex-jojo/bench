# Install Preview for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview component to meet the required output of `preview_ready` when it is not already available.

## Possible Strategies
1. Inspect the current state of the workstation to confirm if `preview_ready` is already available.
2. If `preview_ready` is not present, install the Preview component using the dedicated `install_preview` tool.
3. Submit the workstation once `preview_ready` is confirmed as available.

## Retrieved Lessons
- **dependency-cu12-cu12-r14**: Installing components requires verifying prerequisites and avoiding single-use voids.
- **dependency-cu12-cu12-r01**: Starting stock validation ensures only missing components are installed.

## Execution Checklist
1. **Inspect** the workstation to check if `preview_ready` is already available in `available_outputs`.
2. If `preview_ready` is not present:
   - **Install Preview** using `install_preview` to produce `preview_ready`.
3. **Submit** the workstation via `submit_installation` once `preview_ready` is confirmed as ready.

## Cautions
- Installing a component that is already ready will void the image and end the order. Always verify readiness before installation.
- Ensure no missing prerequisites exist for `preview_ready` before installation.
- Submit only when all requested outputs (`preview_ready`) are confirmed as ready.