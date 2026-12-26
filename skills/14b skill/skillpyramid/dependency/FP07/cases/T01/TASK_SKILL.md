# Floor-Plan Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construction-modeling task to deliver a complete_model containing room floors and walls with all scheduled door openings, using source_sheets as starting_stock.

## Possible Strategies
1. Calibrate drawing fragments to establish metric alignment
2. Process wall axes through a standardized pipeline to define room boundaries
3. Build structural elements (floors and walls) in sequence with required dependencies
4. Integrate door openings after resolving their model coordinates

## Retrieved Lessons
- **Wall Network Pipeline**: Use split_intersections → weld_endpoints → build_wall_footprints → trace_rooms to generate room_boundaries (from wall-network-and-room-boundary-processing-pipeline)
- **Floor Slab Dependency**: build_floor_slabs requires room_boundaries as input (from dependency-fp07-r16)
- **Door Position Sequence**: resolve_door_positions must precede cut_openings (from dependency-fp07-r06)
- **Submission Requirements**: publish only when floor_slabs and walls_with_openings are both confirmed (from dependency-fp07-r16)

## Execution Checklist
1. [Inspect starting_stock] Confirm source_sheets availability
2. Calibrate fragments:
   - calibrate_east_sheet (if east_metric not in inventory)
   - calibrate_west_sheet (if west_metric not in inventory)
3. Stitch fragments:
   - stitch_sheets (requires east_metric + west_metric)
4. Extract wall axes:
   - extract_wall_axes
5. Process wall network:
   - split_intersections (requires wall_axes + assembled_plan)
   - weld_endpoints (requires split_axes)
   - build_wall_footprints (requires wall_network)
   - trace_rooms (requires wall_footprints)
6. Build floor slabs:
   - build_floor_slabs (requires room_boundaries)
7. Resolve door positions:
   - resolve_door_positions (requires room_boundaries)
8. Prepare wall solids:
   - extrude_walls (if wall_solids not in starting_stock)
9. Cut openings:
   - cut_openings (requires wall_solids + door_positions)
10. Final verification:
    - Confirm inventory contains floor_slabs and walls_with_openings
11. Submit:
    - publish (only when all required outputs are confirmed)

## Cautions
- Never repeat operations that have already been completed (single-use processing)
- Ensure assembled_plan is fully calibrated before wall processing
- Verify door_positions are resolved before cutting openings
- Maintain inventory state checks between operations
- If wall_solids are missing from starting_stock, extrude_walls becomes mandatory
- Resource constraints: 12 work_units available, 14 remaining calls

Current observations and environment feedback always override this skill.