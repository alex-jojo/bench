# Construct Complete Floor-Plan Model

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete floor-plan model with all scheduled door openings through systematic integration of structural (walls, floors) and spatial (rooms, door positions) components.

## Possible Strategies
1. **Calibrate fragments** to align east/west sheets using `calibrate_east_sheet` and `calibrate_west_sheet` if needed.
2. **Extract wall axes** to establish spatial framework with `extract_wall_axes`.
3. **Split intersections** to define wall junctions with `split_intersections`.
4. **Weld endpoints** to create coherent wall networks with `weld_endpoints`.
5. **Build wall footprints** and extrude walls for structural base with `build_wall_footprints` and `extrude_walls`.
6. **Trace rooms** to identify enclosed spaces and boundaries with `trace_rooms`.
7. **Build floor slabs** to define room floors with `build_floor_slabs`.
8. **Resolve door positions** to locate scheduled openings with `resolve_door_positions`.
9. **Cut openings** to integrate door placements into walls with `cut_openings`.
10. **Publish** the final model after all artifacts are confirmed.

## Retrieved Lessons
- **construct-floor-plan-model**: Sequential integration of wall/room processing to create a complete model.
- **sequential-integration-of-structural-and-spatial-components**: Component coordination through structured workflows.
- **dependency-fp08-r13**: Valid sequence of `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `trace_rooms` → `build_floor_slabs` → `resolve_door_positions` → `cut_openings` → `publish`.
- **dependency-fp08-r14**: Dependency chain `trace_rooms` → `resolve_door_positions` → `cut_openings` for `walls_with_openings`.

## Execution Checklist
1. **Extract wall axes** (`extract_wall_axes`) to define spatial framework.
2. **Split intersections** (`split_intersections`) to identify wall junctions.
3. **Weld endpoints** (`weld_endpoints`) to create wall network.
4. **Build wall footprints** (`build_wall_footprints`) and **extrude walls** (`extrude_walls`) for structural base.
5. **Trace rooms** (`trace_rooms`) to identify room boundaries.
6. **Build floor slabs** (`build_floor_slabs`) to define room floors.
7. **Resolve door positions** (`resolve_door_positions`) to locate openings.
8. **Cut openings** (`cut_openings`) to integrate doors into walls.
9. **Publish** (`publish`) only when all required outputs (`floor_slabs`, `wall_solids`, `door_positions`, `walls_with_openings`, `assembled_plan`) are confirmed in inventory.

## Cautions
- Avoid repeating completed processing steps (e.g., `cut_openings` after `walls_with_openings` is already present).
- Verify all required outputs are present before publication.
- If `assembled_plan` is in starting stock, calibration steps may be redundant.
- Ensure `resolve_door_positions` uses `room_boundaries` from `trace_rooms` for accurate opening placement.
- Single-use processing: No redundant steps or repeated operations.