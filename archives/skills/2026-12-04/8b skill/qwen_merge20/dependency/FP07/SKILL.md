

```markdown
# FP07 Skill: Complete Model Assembly with Floor Slabs and Openings

## Application Procedure
1. **Stitch Sheets**: Use `stitch_sheets` to create `assembled_plan` from source sheets.
2. **Extract Wall Axes**: Run `extract_wall_axes` to generate `wall_axes`.
3. **Split Intersections**: Execute `split_intersections` to produce `split_axes`.
4. **Weld Endpoints**: Use `weld_endpoints` to form `wall_network`.
5. **Build Wall Footprints**: Run `build_wall_footprints` to generate `wall_footprints`.
6. **Trace Rooms**: Execute `trace_rooms` to derive `room_boundaries`.
7. **Build Floor Slabs**: Use `build_floor_slabs` with `room_boundaries` to create `floor_slabs`.
8. **Resolve Door Positions**: Run `resolve_door_positions` using `wall_network`, `wall_footprints`, and `room_boundaries` to produce `door_positions`.
9. **Extrude Walls**: Execute `extrude_walls` to generate `wall_solids`.
10. **Cut Openings**: Use `cut_openings` with `wall_solids` and `door_positions` to produce `walls_with_openings`.
11. **Publish**: Submit the final deliverable via `publish` only when all outputs (`assembled_plan`, `floor_slabs`, `walls_with_openings`, etc.) are confirmed.

## Conditional Rules
- **Stitch Sheets First**: `assembled_plan` is required for all subsequent steps. If missing, `stitch_sheets` must be executed first.
- **Wall Network Dependency**: `weld_endpoints` (step 4) must precede `build_wall_footprints` (step 5) to ensure coherent wall geometry.
- **Room Boundaries Required**: `trace_rooms` (step 6) is mandatory for `build_floor_slabs` (step 7). Skipping it voids the floor slab creation.
- **Door Position Resolution**: `resolve_door_positions` (step 8) requires `wall_network`, `wall_footprints`, and `room_boundaries` to be completed. Missing any of these invalidates the step.
- **Extrude Walls Before Openings**: `extrude_walls` (step 9) must precede `cut_openings` (step 10) to generate `wall_solids` for openings.
- **Publication Final Check**: `publish` is only valid when all deliverables (`floor_slabs`, `walls_with_openings`, `assembled_plan`) are confirmed in inventory.

## Unresolved Cases
1. **Calibration Omission**: The trajectory bypasses `calibrate_east_sheet`/`calibrate_west_sheet`, assuming source sheets are already aligned. This may not apply universally but is valid for FP07.
2. **Alternative Openings Path**: If `wall_solids` were pre-existing, could `cut_openings` bypass `extrude_walls`? Evidence from R09 and R19 rules this out for this instance.
3. **Room Boundaries Redundancy**: Could `trace_rooms` be skipped if `wall_network` or `split_axes` infer room boundaries? R13 confirms `trace_rooms` is indispensable here.
4. **Door Position Independence**: Could `resolve_door_positions` operate without `room_boundaries`? R20 shows it can, but this is an exception to the general rule for FP07.

## Notes
- All steps are single-use; repeating any action voids the candidate.
- Failed submissions (e.g., missing `floor_slabs` in R02) are case-specific and do not invalidate the sequence for other instances.
- This skill applies strictly to FP07's starting_stock and observed trajectory. Generalization requires validation across other instances.
```