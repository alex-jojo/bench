# Install Preview Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview component to achieve the target output of `preview_ready` while respecting prerequisites and resource constraints.

## Possible Strategies
1. Verify that all prerequisites for `install_preview` are met using `inspect`
2. Install `install_preview` directly if prerequisites are satisfied
3. Submit the installation when `preview_ready` is confirmed

## Retrieved Lessons
- **Runtime Dependency**: `runtime_ready` must be present (already in starting_stock)
- **Raster Prerequisite**: `raster_ready` is available in starting_stock, satisfying a known prerequisite
- **Single-Use Constraint**: Installing with missing prerequisites voids the image

## Execution Checklist
- [ ] Call `inspect` to confirm `raster_ready` is in available_outputs
- [ ] Verify no missing prerequisites (confirmed by starting_stock)
- [ ] Execute `install_preview` to produce `preview_ready`
- [ ] Call `submit_installation` when `preview_ready` is confirmed

## Cautions
- Do not install `install_preview` if `raster_ready` is missing
- Ensure no work units are exhausted before submission
- Submission ends the work order immediately

Current observations and environment feedback always override this skill.