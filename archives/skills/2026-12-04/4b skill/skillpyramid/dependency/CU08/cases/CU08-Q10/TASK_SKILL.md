# Preview Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview component to achieve the required output `preview_ready` when it is missing from the workstation.

## Possible Strategies
1. Inspect the current state of the workstation to confirm `preview_ready` is not already available.
2. Install the `install_preview` tool to unlock `preview_ready`.
3. Submit the workstation once `preview_ready` is confirmed.

## Retrieved Lessons
- **sequential-component-installation-schema**: Install components in a sequence that respects dependencies. However, since `preview_ready` has no listed prerequisites, it can be installed directly.
- **dependency-cu08-cu08-r01**: Verify that no other components are missing before installation. The starting stock includes all required components except `preview_ready`.

## Execution Checklist
1. **Inspect** the workstation to confirm `preview_ready` is not in `available_outputs`.
2. **Install** the `install_preview` tool to produce `preview_ready`.
3. **Submit** the workstation using `submit_installation` once `preview_ready` is confirmed.

## Cautions
- Do not install `install_preview` if `preview_ready` is already available, as this would void the image.
- Ensure no other components are missing before installation. Installing a ready component voids the image.
- Submit only when all requested outputs (`preview_ready`) are ready.