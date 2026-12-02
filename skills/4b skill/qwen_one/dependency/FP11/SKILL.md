

```markdown
# Floor Plan Processing Skill

## Supported Rules
1. **Calibrate Sheets First**: Always calibrate east and west sheets (`calibrate_east_sheet`, `calibrate_west_sheet`) before stitching fragments (`stitch_sheets`) to generate `assembled_plan`.
2. **Axial Preparation**: Extract wall axes (`extract_wall_axes`) and split intersections (`split_intersections`) to create `split_axes` before welding endpoints (`weld_endpoints`).
3. **Room Tracing**: Trace rooms (`trace_rooms`) to derive `room_boundaries` before building floor slabs (`build_floor_slabs`) or wall footprints (`build_wall_footprints`).
4. **Door Positioning**: Resolve door positions (`resolve_door_positions`) only after tracing rooms and extruding walls (`extrude_walls`) to ensure model coordinates are accurate.
5. **Openings Handling**: Cut openings (`cut_openings`) only after resolving door positions and extruding walls to generate `walls_with_openings`.

## Applicability
- **Floor Slabs**: Follow `calibrate → stitch → extract → split → weld → trace → build_floor_slabs → publish`.
- **Walls with Openings**: Follow `calibrate → stitch → extract → split → weld → trace → extrude → resolve → cut → publish`.
- **Door Positions**: Follow `calibrate → stitch → extract → split → weld → trace → resolve → publish`.

## Unresolved Cases
- **R02**: Failed to publish `complete_model` due to missing `walls_with_openings` (steps skipped `cut_openings`).
- **R08**: `build_wall_footprints` voided because `wall_network` was incomplete (missing `split_intersections`).
- **R11**: `resolve_door_positions` voided due to missing `room_boundaries` (traced rooms not completed).

## Trajectory Evidence
- **Success**: R01, R03, R05, R10, R13, R14, R16, R18 (followed full sequence with required outputs).
- **Failure**: R02, R04, R06, R07, R08, R09, R11, R15, R17, R19 (missed critical steps or voided operations).
```