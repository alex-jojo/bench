# Complete Model Assembly Chain

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Orchestrate the sequential execution of wall network creation, room boundary tracing, floor slab construction, and door/opening integration to achieve a complete architectural model.

## Possible Strategies
1. **Wall Network Foundation**: Use `weld_endpoints` on existing `wall_network` to ensure structural continuity
2. **Floor Slab Construction**: Build `floor_slabs` after establishing `room_boundaries` from `trace_rooms`
3. **Wall Extrusion**: Generate `wall_solids` from `wall_footprints` for 3D structure
4. **Door Positioning**: Resolve `door_positions` using `room_boundaries` and `wall_network`
5. **Opening Integration**: Cut openings with `cut_openings` after resolving door positions
6. **Final Publication**: Export `complete_model` when all artifacts are available

## Retrieved Lessons
- Wall network and room boundaries are prerequisites for floor slab construction (dependency-fp08-r02)
- Door positions require spatial context from wall network and room boundaries (dependency-fp08-r01)
- Sequential processing ensures dependencies are met before critical operations (dependency-fp08-r05)

## Execution Checklist
1. **Verify Starting Stock**  
   - Confirm `assembled_plan`, `metric_mosaic`, `split_axes`, `wall_axes`, `wall_network`, `room_boundaries` are present

2. **Construct Floor Slabs**  
   - Use `build_floor_slabs` with `room_boundaries` and `wall_network`  
   - Verify output `floor_slabs` is in inventory

3. **Generate Wall Solids**  
   - Execute `extrude_walls` with `wall_footprints`  
   - Confirm `wall_solids` is produced

4. **Resolve Door Positions**  
   - Run `resolve_door_positions` using `room_boundaries` and `wall_network`  
   - Check for `door_positions` in inventory

5. **Cut Wall Openings**  
   - Apply `cut_openings` with `wall_solids` and `door_positions`  
   - Ensure `walls_with_openings` is generated

6. **Final Publication**  
   - Use `publish` when `floor_slabs`, `walls_with_openings`, and `room_boundaries` are confirmed  
   - Verify `complete_model` is in available_outputs

## Cautions
- Do not skip `trace_rooms` before `build_floor_slabs` (dependency-fp08-r13)
- Avoid parallel processing of `resolve_door_positions` and `cut_openings` (dependency-fp08-r16)
- Ensure all spatial dependencies are resolved before calibration (dependency-fp08-r05)
- Cannot repeat completed operations like `weld_endpoints` or `extrude_walls`

Current observations and environment feedback always override this skill.