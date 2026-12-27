# Install Preview for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview component to achieve `preview_ready` when it is not already available in the starting stock.

## Possible Strategies
Install the `install_preview` tool directly since `preview_ready` is not in the starting stock and no prerequisites are missing.

## Retrieved Lessons
- **standardized-sequential-component-installation**: Ensure components are installed in the correct order, though this is not required here as `preview_ready` has no dependencies.
- **dependency-cu09-cu09-r20**: Avoid unnecessary installations to conserve resources.

## Execution Checklist
1. Confirm `preview_ready` is not in `available_outputs` (it is not, per starting stock).
2. Install `install_preview` to produce `preview_ready`.
3. Verify `preview_ready` is now in `available_outputs`.
4. Submit the work order when `preview_ready` is confirmed.

## Cautions
- Do not install other components unnecessarily to preserve work units and release candidates.
- Ensure no missing prerequisites exist for `install_preview` (none are listed in the starting stock).
- Submit immediately after installation to complete the work order.

Current observations and environment feedback always override this skill.