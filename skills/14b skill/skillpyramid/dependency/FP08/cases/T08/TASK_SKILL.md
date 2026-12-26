# Floor Slab Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver floor slabs for enclosed rooms by reusing wall network and room boundary generation, then building slabs directly from room boundaries

## Possible Strategies
1. Assemble source sheets into a unified plan (stitch_sheets)
2. Process wall axes into a connected network (extract_wall_axes → split_intersections → weld_endpoints)
3. Identify room boundaries from the wall network (trace_rooms)
4. Generate floor slabs using room boundaries (build_floor_slabs)
5. Verify inventory and publish deliverable (publish)

## Retrieved Lessons
- dependency-fp08-r12: Emphasizes reuse of existing outputs for floor slab delivery
- dependency-fp08-r15: Highlights dependency on room boundary identification before slab generation
- dependency-fp08-r09: Shows workflow patterns for assembling plans from source sheets

## Execution Checklist
1. Confirm source_sheets are available in starting_stock
2. [reuse skill: wall-network-and-room-boundary-generation | when: wall axes available | provides: wall_network and room_boundaries]
   - This includes: extract_wall_axes → split_intersections → weld_endpoints → trace_rooms
3. Execute `build_floor_slabs` using room_boundaries as input
4. Verify presence of `floor_slabs` in confirmed inventory
5. Use `publish` to submit deliverable when all requirements are met

## Cautions
- Avoid repeating processing steps that already exist in starting_stock
- Verify wall_network completeness before tracing rooms
- Ensure assembled_plan is available before processing wall axes
- Skip extrude_walls and cut_openings if door positioning is not required
- Do not calibrate fragments if metric_mosaic is already present in starting_stock

Current observations and environment feedback always override this skill.

## Reuse Plan
[reuse skill: wall-network-and-room-boundary-generation | when: the workflow needs wall-network-and-room-boundary-generation | provides: Generate connected wall framework and room boundaries from planar geometry]