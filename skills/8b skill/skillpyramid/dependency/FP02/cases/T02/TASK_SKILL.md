# Door Position Resolution Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve scheduled door positions in model coordinates using existing spatial data and calibration artifacts.

## Possible Strategies
1. Validate prerequisite artifacts (assembled_plan, metric_mosaic, wall_network)
2. Execute coordinate-based door position resolution
3. Confirm output completeness before submission

## Retrieved Lessons
- **wall-openings-preparation**: Requires sequential execution of core operations, but door position resolution is a standalone prerequisite for publication
- **dependency-fp02-r07**: Explicitly mandates execution of `resolve_door_positions` before `publish` for valid output
- **dependency-fp02-r09**: Confirms `wall_network` and `metric_mosaic` are critical inputs for coordinate alignment

## Execution Checklist
- [ ] Confirm `assembled_plan`, `metric_mosaic`, and `wall_network` are in available_outputs
- [ ] Execute `resolve_door_positions` to generate door_positions
- [ ] Use `inspect` to verify `door_positions` appears in available_outputs
- [ ] When all required outputs confirmed, use `publish` to finalize deliverable

## Cautions
- Ensure all spatial calibration artifacts are available before execution
- Avoid redundant processing of completed operations
- Verify coordinate system alignment through `metric_mosaic` before final output
- Do not attempt `publish` without confirmed `door_positions` in inventory

Current observations and environment feedback always override this skill.