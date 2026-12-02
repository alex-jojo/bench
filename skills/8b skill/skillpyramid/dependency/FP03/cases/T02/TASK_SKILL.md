# Door Position Resolution in Floor Plans

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates by integrating wall solids, room boundaries, and calibrated drawing fragments to produce the required `door_positions` output.

## Possible Strategies
1. Verify `room_boundaries` exists via `trace_rooms` if missing
2. Ensure `wall_solids` are available through `extrude_walls` from `wall_network`
3. Use `resolve_door_positions` with wall solids and calibrated sheets to generate door positions
4. Confirm `door_positions` is in available_outputs before final submission

## Retrieved Lessons
- From dependency-fp03-r15: Requires room boundaries from wall networks and calibrated sheets for accurate door positioning
- From dependency-fp03-r17: Door positions must precede wall openings; trace_rooms is prerequisite for door placement context
- From dependency-fp03-r18: Leverages pre-existing `assembled_plan` and `wall_network` to avoid redundant calibration steps

## Execution Checklist
- [ ] Confirm `room_boundaries` exists in available_outputs (if not, execute `trace_rooms` using `wall_network`)
- [ ] Verify `wall_solids` are present (if not, run `extrude_walls` from `wall_network`)
- [ ] Execute `resolve_door_positions` with `wall_solids` and calibrated fragments (`assembled_plan`, `east_metric`, `west_metric`)
- [ ] Validate `door_positions` appears in available_outputs
- [ ] Use `publish` tool once all required artifacts are confirmed

## Cautions
- Requires sequential processing; missing `wall_footprints` will block wall extrusion
- Depends on pre-existing `wall_network` and calibrated fragments from starting stock
- Cannot parallelize steps due to dependency hierarchy; repeating operations voids the candidate
- Ensure `assembled_plan` is properly aligned before resolving door positions

Current observations and environment feedback always override this skill.