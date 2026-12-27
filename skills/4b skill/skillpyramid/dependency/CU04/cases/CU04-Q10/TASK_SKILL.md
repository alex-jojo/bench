# Install Preview for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview component to achieve the required output of `preview_ready` when it is not already available in the starting stock.

## Possible Strategies
Install the `install_preview` tool directly since the task context indicates no dependencies for `preview_ready` and the starting stock explicitly states no other installations have been performed.

## Retrieved Lessons
- **sequential-component-installation-pattern**: Apply direct installation when no dependencies are indicated.
- **dependency-cu04-cu04-r14**: Confirm that `preview_ready` does not require unlisted prerequisites, as the starting stock includes all necessary components.

## Execution Checklist
1. **Inspect available_outputs** to confirm `preview_ready` is not already present (as stated in starting_stock).
2. **Install the Preview component** using `install_preview` to produce `preview_ready`.
3. **Submit the installation** via `submit_installation` once `preview_ready` is confirmed in `available_outputs`.

## Cautions
- Ensure no prerequisites are missing before installation. The starting stock explicitly states no other installations have been performed, so `preview_ready` can be installed directly.
- Avoid installing components already ready or with missing prerequisites, as this voids the image.
- Submit only when `preview_ready` is confirmed as available in `available_outputs`.

Current observations and environment feedback always override this skill.