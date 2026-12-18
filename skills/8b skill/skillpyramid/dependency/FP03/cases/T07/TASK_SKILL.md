# Wall Openings Assembly Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Prepare architectural walls with scheduled openings by assembling drawings, resolving door positions, extruding walls, and cutting openings.

## Possible Strategies
1. Assemble plan fragments into a unified coordinate system using `stitch_sheets`
2. Extract wall axes and split intersections to form a wall network
3. Trace rooms to define boundaries for door positioning
4. Resolve door positions using assembled plan, wall network, and room boundaries
5. Build wall footprints and extrude them into 3D solids
6. Cut openings in wall solids using resolved door positions

## Retrieved Lessons
- **Dependency Chain**: `resolve_door_positions` requires `assembled_plan`, `wall_network`, and `room_boundaries` (from dependency-fp03-r03)
- **Wall Construction**: `extrude_walls` depends on `build_wall_footprints` (from dependency-fp03-r17)
- **Cutting Requirements**: `cut_openings` needs both `wall_solids` and `door_positions` (from dependency-fp03-r17)
- **Assembly Sequence**: `stitch_sheets → extract_wall_axes → split_intersections → weld_endpoints → trace_rooms` (from dependency-fp03-r11)

## Execution Checklist
- Confirm `assembled_plan` is available (from `stitch_sheets`)
- Verify `wall_network` exists (from `weld_endpoints`)
- Ensure `room_boundaries` is present (from `trace_rooms`)
- Check `wall_footprints` availability (from `build_wall_footprints`)
- Validate `wall_solids` exists (from `extrude_walls`)
- Confirm `door_positions` is in inventory (from `resolve_door_positions`)
- Execute `cut_openings` with `walls_with_openings` as output
- Use `publish` when all required outputs are confirmed

## Cautions
- Missing `east_metric` may prevent plan assembly; check inventory before `stitch_sheets`
- Repeating any step after success voids the candidate (per common_instructions)
- Ensure `wall_solids` and `door_positions` are both present before `cut_openings`
- Monitor work units: 12 available for this task
- Submission requires all deliverable artifacts in inventory

Current observations and environment feedback always override this skill.