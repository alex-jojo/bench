# Preview Installation Requirement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview component (preview_ready) as the sole missing output required for the workstation, leveraging pre-installed dependencies.

## Possible Strategies
Install Preview directly since it is the only missing component, following the pattern from dependency-cu02-cu02-r08 for single-component installation when dependencies are satisfied.

## Retrieved Lessons
- **runtime-installation-prerequisite**: Confirms Runtime is already installed as per starting_stock
- **dependency-cu02-cu02-r08**: Demonstrates pattern for installing single missing component when dependencies are satisfied
- **dependency-cu02-cu02-r06**: Shows validation of component readiness before installation

## Execution Checklist
1. Confirm preview_ready is not already in available_outputs (inspect if needed)
2. Execute `install_preview` to produce preview_ready
3. Verify preview_ready is available via inspection
4. Submit using `submit_installation` when all required outputs are ready

## Cautions
- Avoid installing Preview if unlisted prerequisites exist (not indicated in current context)
- Ensure only one installation attempt is made (installation is single-use)
- Verify submission occurs only when all required outputs (specifically preview_ready) are ready

Current observations and environment feedback always override this skill.