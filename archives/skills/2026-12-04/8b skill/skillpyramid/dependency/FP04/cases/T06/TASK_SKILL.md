# Door Position Resolution Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `door_positions` using existing `assembled_plan` and `metric_mosaic` for coordinate calibration.

## Possible Strategies
1. Verify `assembled_plan` and `metric_mosaic` are available in inventory
2. Use `resolve_door_positions` to map scheduled openings to model coordinates
3. Publish the final deliverable once all requirements are met

## Retrieved Lessons
- **dependency-fp04-r01**: Requires `wall_network` and `room_boundaries` for accurate positioning (assumed available through `assembled_plan`)
- **dependency-fp04-r06**: Directly uses `resolve_door_positions` when wall structures are implicitly defined in `assembled_plan`
- **dependency-fp04-r12**: Follows floor-plan completion sequence but skips extrusion steps due to available calibration data

## Execution Checklist
- [ ] Confirm `assembled_plan` and `metric_mosaic` are in available_outputs
- [ ] Execute `resolve_door_positions` to generate `door_positions`
- [ ] Use `publish` to submit deliverable when all required outputs are present

## Cautions
- Assumes `assembled_plan` contains implicit wall network data
- Requires valid metric calibration from `metric_mosaic`
- No fallback for missing wall_solids/walls_with_openings in starting stock

Current observations and environment feedback always override this skill.