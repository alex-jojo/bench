# Assemble Complete Floor-Plan Model

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Floor-Plan Model Assembly: Deliver a complete_model with `floor_slabs` and `walls_with_openings` by processing wall geometry, calibrating drawing fragments, and integrating door openings.

## Possible Strategies
1. **Verify Inventory**: Confirm `assembled_plan` and `source_sheets` are present in starting_stock.
2. **Calibrate Drawing**: Use `calibrate_mosaic` to ensure the assembled_plan is calibrated into `metric_mosaic`.
3. **Process Wall Geometry**: 
   - Extract wall axes (`extract_wall_axes`) → Split intersections (`split_intersections`) → Weld endpoints into a connected wall network (`weld_endpoints`).
4. **Generate Wall Footprints**: Use `build_wall_footprints` to define wall boundaries.
5. **Extrude Walls**: Use `extrude_walls` to generate `wall_solids` from `wall_footprints`.
6. **Trace Rooms**: Use `trace_rooms` to identify `room_boundaries` for floor slab generation.
7. **Build Floor Slabs**: Use `build_floor_slabs` to produce `floor_slabs` for enclosed rooms.
8. **Position Doors**: Use `resolve_door_positions` to locate openings in model coordinates.
9. **Cut Openings**: Use `cut_openings` to produce `walls_with_openings` from `wall_solids` and `door_positions`.
10. **Publish Model**: Confirm `floor_slabs` and `walls_with_openings` are in inventory → Use `publish` to export the `complete_model`.

## Retrieved Lessons
- **assemble-complete-floor-plan-model**: Sequential processing of wall geometry (axes, splits, welding) must precede floor slabs and door openings. Calibration (`calibrate_mosaic`) ensures alignment of drawing fragments.
- **dependency-fp08-r20**: `build_floor_slabs` must precede `extrude_walls` to ensure spatial coherence. `resolve_door_positions` must occur before `cut_openings`.
- **dependency-fp08-r05**: Wall geometry processing (splitting, welding) is required to generate `wall_network` before footprint construction and extrusion.

## Execution Checklist
1. **Inspect** available_outputs to confirm `assembled_plan` and `source_sheets` are present.
2. **Calibrate** the assembled_plan using `calibrate_mosaic` if `metric_mosaic` is missing.
3. **Extract wall axes** (`extract_wall_axes`) to define initial wall geometry.
4. **Split intersections** (`split_intersections`) to handle crossings and junctions.
5. **Weld endpoints** (`weld_endpoints`) to form a connected wall network.
6. **Build wall footprints** (`build_wall_footprints`) to define wall boundaries.
7. **Extrude walls** (`extrude_walls`) to generate `wall_solids` from footprints.
8. **Trace rooms** (`trace_rooms`) to identify `room_boundaries` for floor slab generation.
9. **Build floor slabs** (`build_floor_slabs`) to produce `floor_slabs` for enclosed rooms.
10. **Resolve door positions** (`resolve_door_positions`) to locate openings in model coordinates.
11. **Cut openings** (`cut_openings`) to produce `walls_with_openings` from `wall_solids` and `door_positions`.
12. **Publish** (`publish`) only when `floor_slabs` and `walls_with_openings` are confirmed in inventory.

## Cautions
- Avoid repeating operations already in starting_stock (e.g., `assembled_plan`).
- Ensure work_units budget (12) covers all operations (10 steps max).
- Verify `door_positions` are resolved before `cut_openings` to avoid voiding the candidate.
- Cannot exceed remaining_calls (14) during execution.
- If `metric_mosaic` is already in starting_stock, skip `calibrate_mosaic`.

Current observations and environment feedback always override this skill.