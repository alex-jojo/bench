# Assemble Complete Architectural Model with Door Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with room floors, walls, and scheduled door openings by executing core construction operations in the correct sequence.

## Possible Strategies
1. Resolve door positions using wall network geometry
2. Construct wall footprints and extrude walls to create solids
3. Cut openings at resolved door positions
4. Build floor slabs using room boundaries
5. Verify all required outputs before final publication

## Retrieved Lessons
- **resolve-door-positions**: Critical for accurate opening scheduling (dependency-fp12-r17)
- **extrude_walls → cut_openings sequence**: Walls must exist before openings can be cut (dependency-fp12-r09)
- **wall_footprints → wall_solids**: Foundation for structural geometry (dependency-fp12-r12)
- **floor_slabs dependency**: Requires room boundaries from trace_rooms (dependency-fp12-r03)

## Execution Checklist
1. **Validate wall network**:
   - Ensure `wall_network` exists from `weld_endpoints` or `split_intersections`
   - Use `inspect` to confirm `wall_network` in `available_outputs`

2. **Resolve door positions**:
   - Execute `resolve_door_positions` with `wall_network` and `room_boundaries`
   - Verify `door_positions` appears in `available_outputs`

3. **Construct walls**:
   - Run `build_wall_footprints` to generate `wall_footprints`
   - Execute `extrude_walls` to create `wall_solids`
   - Confirm `wall_solids` in `available_outputs`

4. **Cut door openings**:
   - Use `cut_openings` with `wall_solids` and `door_positions`
   - Validate `walls_with_openings` appears in `available_outputs`

5. **Build floor slabs**:
   - Execute `build_floor_slabs` using `room_boundaries` (from `trace_rooms`)
   - Confirm `floor_slabs` in `available_outputs`

6. **Final verification**:
   - Use `inspect` to ensure `floor_slabs`, `wall_solids`, `walls_with_openings`, and `metric_mosaic` are present
   - Check `available_outputs` contains all required deliverables

7. **Publish complete model**:
   - Execute `publish` when all prerequisites are confirmed
   - Verify `complete_model` is exported successfully

## Cautions
- Missing `wall_network` data will block door position resolution
- Repeating operations after completion voids the candidate
- Ensure `metric_mosaic` is available from starting stock (already present)
- Do not skip `resolve_door_positions` before `cut_openings`
- Verify all required outputs are in `available_outputs` before final publication

Current observations and environment feedback always override this skill.