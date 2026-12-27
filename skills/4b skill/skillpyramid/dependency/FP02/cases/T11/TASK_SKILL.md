# Deliver Room Floor Slabs

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate and verify floor slabs for all enclosed rooms using the provided tools and starting stock.

## Possible Strategies
1. **Calibrate the assembled drawing** to align fragments.
2. **Extract wall axes** and **split intersections** to define wall network.
3. **Weld endpoints** to form a coherent wall network.
4. **Build wall footprints** and **extrude walls** to create wall solids.
5. **Resolve door positions** and **cut openings** in walls.
6. **Trace rooms** to define room boundaries.
7. **Build floor slabs** to finalize the plan.
8. **Publish** the complete model only when all artifacts are confirmed.

## Retrieved Lessons
- **Calibrate the mosaic** (`calibrate_mosaic`) to align fragments if not already done.
- **Extract wall axes** (`extract_wall_axes`) and **split intersections** (`split_intersections`) to define wall network.
- **Weld endpoints** (`weld_endpoints`) to form a coherent wall network.
- **Build wall footprints** (`build_wall_footprints`) and **extrude walls** (`extrude_walls`) to create wall solids.
- **Resolve door positions** (`resolve_door_positions`) and **cut openings** (`cut_openings`) to account for door placements.
- **Trace rooms** (`trace_rooms`) to define room boundaries.
- **Build floor slabs** (`build_floor_slabs`) is required to produce the deliverable.
- **Publish** (`publish`) only when all required outputs are confirmed.

## Execution Checklist
1. **Inspect** the inventory to confirm `floor_slabs` are present. If not, proceed with the following steps:
   - **Calibrate the mosaic** (`calibrate_mosaic`) to align fragments.
   - **Extract wall axes** (`extract_wall_axes`) to identify wall axes across the plan.
   - **Split intersections** (`split_intersections`) to split axes at crossings.
   - **Weld endpoints** (`weld_endpoints`) to join coincident endpoints into a wall network.
   - **Build wall footprints** (`build_wall_footprints`) to construct wall footprints.
   - **Extrude walls** (`extrude_walls`) to generate full-height wall solids.
   - **Resolve door positions** (`resolve_door_positions`) to locate openings in model coordinates.
   - **Cut openings** (`cut_openings`) to create openings in walls.
   - **Trace rooms** (`trace_rooms`) to identify enclosed rooms and their boundaries.
   - **Build floor slabs** (`build_floor_slabs`) to finalize the plan.
2. **Publish** the deliverable only when `floor_slabs` and all required outputs are confirmed in the inventory.

## Cautions
- Repeating completed processing or using missing inputs voids the order.
- Ensure all required outputs (`floor_slabs`, `walls_with_openings`, `door_positions`, `room_boundaries`) are present before publishing.
- The `assembled_plan` from the starting stock may already be calibrated, but verify with `inspect` if in doubt.
- Single-use processing: No step may be repeated or omitted.
- If `floor_slabs` are not in the inventory after all steps, the order is voided.