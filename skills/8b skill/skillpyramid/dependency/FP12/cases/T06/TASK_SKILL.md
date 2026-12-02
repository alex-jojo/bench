# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `door_positions` by resolving scheduled door openings using calibrated wall geometry from the assembled plan.

## Possible Strategies
1. Extract wall axes from the assembled plan
2. Split axes at intersections
3. Weld endpoints to form wall network
4. Resolve door positions using wall network
5. Verify output before submission

## Retrieved Lessons
- **resolve-door-positions**: Requires wall geometry input (network or solids) for accurate coordinate resolution
- **dependency-fp12-r01**: Assembled_plan must be processed through axis extraction and network formation before door positioning
- **dependency-fp12-r10**: Wall network foundation is critical for room boundary identification and door scheduling

## Execution Checklist
- [ ] Confirm `assembled_plan` is in available_outputs
- [ ] Execute `extract_wall_axes` to identify wall alignment lines
- [ ] Run `split_intersections` to separate axis crossings
- [ ] Apply `weld_endpoints` to form continuous wall network
- [ ] [reuse skill: resolve-door-positions | when: wall_network formed | provides: door_positions]
- [ ] Verify `door_positions` appears in available_outputs
- [ ] Use `publish` when all required outputs are confirmed

## Cautions
- Requires proper calibration of assembled_plan before axis extraction
- Cannot repeat resolve_door_positions after completion
- Must precede cut_openings in workflows requiring physical openings
- Wall network must be fully formed before door position resolution
- Ensure all intermediate outputs (wall_axes, split_axes) are available before welding endpoints

Current observations and environment feedback always override this skill.

## Reuse Plan
[reuse skill: resolve-door-positions | when: the workflow needs resolve-door-positions | provides: Locate door positions in model coordinates based on wall geometry.]