# Deliver Floor Slabs for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Architectural floor planning: Generate floor slabs for every enclosed room using room boundaries and wall network as prerequisites.

## Possible Strategies
1. Trace room boundaries using `trace_rooms` to identify enclosed spaces
2. Extract and weld wall axes into a continuous network via `extract_wall_axes` → `split_intersections` → `weld_endpoints`
3. Extrude wall footprints into full-height solids with `extrude_walls`
4. Resolve door positions and cut openings using `resolve_door_positions` → `cut_openings`
5. Construct floor slabs using `build_floor_slabs` after validating dependencies
6. Finalize with `publish` when all requirements are met

## Retrieved Lessons
- **Wall-network dependency**: `build_floor_slabs` requires `wall_network` (from `weld_endpoints`) and `room_boundaries` (from `trace_rooms`) as per dependency-fp02-r05
- **Order dependency**: Room boundary tracing must precede floor slab construction (dependency-fp02-r11)
- **Critical necessity**: Omitting `build_floor_slabs` causes publication failure (dependency-fp02-r15)
- **Complete sequence**: Validated workflow includes `trace_rooms → extract_wall_axes → split_intersections → weld_endpoints → extrude_walls → resolve_door_positions → cut_openings → build_floor_slabs → publish` (dependency-fp02-r20)

## Execution Checklist
1. **Trace rooms**: Execute `trace_rooms` to generate `room_boundaries`  
   - Check: `room_boundaries` in available_outputs

2. **Extract wall axes**: Run `extract_wall_axes` to produce `wall_axes`  
   - Check: `wall_axes` in available_outputs

3. **Split intersections**: Use `split_intersections` to create `split_axes`  
   - Check: `split_axes` in available_outputs

4. **Weld endpoints**: Apply `weld_endpoints` to form `wall_network`  
   - Check: `wall_network` in available_outputs

5. **Extrude walls**: Call `extrude_walls` to generate `wall_solids`  
   - Check: `wall_solids` in available_outputs

6. **Resolve door positions**: Execute `resolve_door_positions` to produce `door_positions`  
   - Check: `door_positions` in available_outputs

7. **Cut openings**: Use `cut_openings` to create `walls_with_openings`  
   - Check: `walls_with_openings` in available_outputs

8. **Build floor slabs**: Run `build_floor_slabs` requiring:  
   - `room_boundaries` (from Step 1)  
   - `wall_network` (from Step 4)  
   - Check: Both prerequisites present in available_outputs

9. **Publish deliverable**: Use `publish` when:  
   - `floor_slabs` is in confirmed inventory  
   - All required outputs (walls_with_openings, room_boundaries) are present  
   - Remaining work units ≥ 0  
   - Remaining calls ≥ 1

## Cautions
- Resource constraints: 12 work units allocated - prioritize critical steps (build_floor_slabs costs 1 unit)
- Dependency validation: Ensure `room_boundaries` and `wall_network` are present before invoking `build_floor_slabs`
- Submission requirement: `publish` can only be used when all required outputs (including `floor_slabs`) are confirmed
- Single-use processing: Cannot repeat completed operations like `trace_rooms` or `weld_endpoints`

Current observations and environment feedback always override this skill.