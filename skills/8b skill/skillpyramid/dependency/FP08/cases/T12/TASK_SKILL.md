# Complete Floor-Plan Model Construction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct a complete floor-plan model with structured walls, room boundaries, and scheduled door openings using sequential processing of structural components.

## Possible Strategies
1. Process wall network from existing axes and footprints
2. Extrude walls to create 3D solids
3. Define room boundaries through spatial analysis
4. Integrate door openings using resolved positions
5. Finalize model with metric calibration and publication

## Retrieved Lessons
- **Wall Network Construction**: Must execute `extract_wall_axes` → `split_intersections` → `weld_endpoints` to create coherent wall network (from dependency-fp08-r05)
- **Structural Dependencies**: `build_wall_footprints` requires wall network, `extrude_walls` requires footprints (from dependency-fp08-r16)
- **Door Integration**: `resolve_door_positions` depends on both `room_boundaries` and `wall_network` (from dependency-fp08-r01)
- **Final Validation**: `publish` requires `floor_slabs`, `walls_with_openings`, and `room_boundaries` to be present (from sequential-processing-complete-floor-plan)

## Execution Checklist
1. **Verify Starting Stock**:
   - Confirm `assembled_plan`, `metric_mosaic`, `split_axes`, `wall_axes`, `wall_footprints`, `wall_network`, `room_boundaries` are available

2. **Process Wall Network**:
   - Execute `extract_wall_axes` if `wall_axes` not present
   - Run `split_intersections` to process axis crossings
   - Use `weld_endpoints` to create continuous wall network

3. **Build Structural Components**:
   - Call `build_wall_footprints` from wall network
   - Execute `extrude_walls` to generate full-height wall solids
   - Run `trace_rooms` to identify room boundaries

4. **Integrate Openings**:
   - Use `resolve_door_positions` with `room_boundaries` and `wall_network`
   - Execute `cut_openings` on wall solids using door positions

5. **Final Validation**:
   - Confirm `floor_slabs` are built using room boundaries
   - Verify `walls_with_openings` is available
   - Check all required outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`) are present

6. **Publish Model**:
   - Use `publish` when all artifacts are confirmed in inventory

## Cautions
- Do not execute `calibrate_mosaic` if `metric_mosaic` is already in starting_stock
- Avoid repeating steps with single-use tools (e.g., `extract_wall_axes` cannot be reused)
- Ensure `resolve_door_positions` only runs after both `room_boundaries` and `wall_network` are available
- Monitor remaining calls and work units to avoid exceeding limits
- If any step fails, restart from the last confirmed inventory state

Current observations and environment feedback always override this skill.