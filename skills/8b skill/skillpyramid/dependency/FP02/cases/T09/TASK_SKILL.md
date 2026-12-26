# Complete Floor-Wall Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with floor slabs, walls, and scheduled door openings using standardized construction sequences.

## Possible Strategies
1. Construct wall footprints and extrude them into solids
2. Resolve door positions using wall network and axis data
3. Cut openings in wall solids based on door positions
4. Build floor slabs using room boundaries and wall solids
5. Verify all required outputs before final publication

## Retrieved Lessons
- **wall-openings-preparation**: Requires sequential execution of build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings
- **dependency-fp02-r08**: build_floor_slabs is mandatory prerequisite for publish
- **dependency-fp02-r04**: Extrusion and opening cuts are required for complete_model
- **dependency-fp02-r12**: Wall construction hierarchy must follow build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings

## Execution Checklist
- [ ] Confirm `assembled_plan` and `source_sheets` are in inventory
- [ ] Execute `build_wall_footprints` to create wall footprints
- [ ] Run `extrude_walls` to generate `wall_solids` from footprints
- [ ] Verify `wall_solids` exists in available_outputs
- [ ] Use `resolve_door_positions` to determine opening coordinates
- [ ] Confirm `door_positions` appears in available_outputs
- [ ] Apply `cut_openings` to create `walls_with_openings`
- [ ] Check `walls_with_openings` is in inventory
- [ ] Execute `trace_rooms` to get `room_boundaries`
- [ ] Run `build_floor_slabs` using `room_boundaries` and `wall_solids`
- [ ] Verify `floor_slabs` exists in available_outputs
- [ ] Use `inspect` to confirm all required outputs are present
- [ ] Call `publish` when all artifacts (floor_slabs, walls_with_openings, room_boundaries, metric_mosaic) are confirmed

## Cautions
- Ensure `split_intersections` and `weld_endpoints` complete before building wall footprints
- Verify `wall_network` and `split_axes` are available for door position resolution
- Confirm `metric_mosaic` is in inventory for calibration reference
- Do not skip `build_floor_slabs` - missing floor slabs will prevent publication
- Validate all intermediate outputs (wall_solids, door_positions) before proceeding
- Check `available_outputs` after each operation to avoid missing dependencies

Current observations and environment feedback always override this skill.