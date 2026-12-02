

```markdown
# Skill: Integrated Model Assembly for Deliverables

## Application Procedure
1. **Stitch Fragments**: Use `stitch_sheets` to generate `assembled_plan` (required for `trace_rooms` and `build_floor_slabs`).
2. **Extract Wall Axes**: Run `extract_wall_axes` to produce `wall_axes` (required for `build_wall_footprints` and `trace_rooms`).
3. **Split Intersections**: Execute `split_intersections` to generate `split_axes` (required for `weld_endpoints`).
4. **Weld Endpoints**: Use `weld_endpoints` to create `wall_network` (required for `build_wall_footprints` and `trace_rooms`).
5. **Build Wall Footprints**: Call `build_wall_footprints` with `wall_network` and `wall_axes` to produce `wall_footprints` (required for `build_floor_slabs`).
6. **Trace Rooms**: Run `trace_rooms` with `wall_footprints` and `wall_axes` to generate `room_boundaries` (required for `build_floor_slabs` and `resolve_door_positions`).
7. **Resolve Door Positions**: Use `resolve_door_positions` with `room_boundaries` and `wall_axes` to produce `door_positions` (required for `cut_openings`).
8. **Build Floor Slabs**: Call `build_floor_slabs` with `room_boundaries` and `wall_footprints` to generate `floor_slabs` (required for `publish`).
9. **Cut Openings**: Execute `cut_openings` with `wall_solids` (from `extrude_walls`) and `door_positions` to produce `walls_with_openings` (required for `complete_model`).
10. **Publish**: Submit using `publish` only when all deliverables (`floor_slabs`, `walls_with_openings`, `door_positions`) are in the inventory.

## Conditional Rules
- **Stitch Sheets First**: `stitch_sheets` must precede `extract_wall_axes` to ensure `assembled_plan` is available for `trace_rooms`.
- **Wall Axes and Network**: `extract_wall_axes` and `split_intersections` must precede `weld_endpoints` to create `wall_network` for `build_wall_footprints`.
- **Room Boundaries**: `trace_rooms` depends on `assembled_plan` and `wall_network` to generate `room_boundaries`, which are required for `build_floor_slabs` and `resolve_door_positions`.
- **Floor Slabs**: `build_floor_slabs` requires `room_boundaries` and `wall_footprints` to produce `floor_slabs` (critical for `publish`).
- **Door Positions**: `resolve_door_positions` must be called after `trace_rooms` to ensure `room_boundaries` are available.
- **Cut Openings**: `cut_openings` requires `wall_solids` (from `extrude_walls`) and `door_positions`. If `wall_solids` are not in the inventory, `extrude_walls` must be executed.
- **Publish Validity**: `publish` is valid only when all required outputs (`floor_slabs`, `walls_with_openings`, `door_positions`) are confirmed in the inventory.

## Resolved Cases
- **Floor Slabs Requirement**: `build_floor_slabs` is mandatory for `floor_slabs` (required for `publish`). Skipping this voids the candidate.
- **Door Positions Requirement**: `resolve_door_positions` is required for `door_positions` (needed for `cut_openings` and `complete_model`).
- **Walls With Openings**: `cut_openings` must be called after `extrude_walls` to generate `wall_solids` and `walls_with_openings`.
- **Single-Use Processing**: Repeating completed tools (e.g., `build_floor_slabs`) voids the candidate and ends the order.

## Unresolved Cases
- **Alternative Sequences**: Could `trace_rooms` be executed before `split_intersections` without requiring `assembled_plan`? The trajectory does not test this path.
- **Door Positions Without `room_boundaries`**: Could `resolve_door_positions` generate `door_positions` without `room_boundaries` or `wall_axes`? No tool in the inventory supports this.
- **Cut Openings Without `wall_solids`**: Is it possible to call `cut_openings` without `extrude_walls` (i.e., using pre-existing `wall_solids`)? The trajectory does not validate this.
- **Room Boundaries Without `wall_network`**: Could `trace_rooms` generate `room_boundaries` without `wall_network` or `wall_footprints`? The trajectory confirms `wall_network` is required.

## Exceptions
- **Starting Stock**: If `wall_solids` are in the starting stock, `extrude_walls` may be skipped. However, `cut_openings` still requires `wall_solids` to produce `walls_with_openings`.
- **Calibration Tools**: `calibrate_east_sheet`, `calibrate_west_sheet`, and `calibrate_mosaic` are optional and not required for the core deliverables unless specified in the task.
- **Metric Mosaic**: `calibrate_mosaic` is not required for `complete_model` unless the deliverable explicitly depends on `metric_mosaic`.

## Notes
- **Failed Submissions**: Rejected `publish` actions indicate missing outputs (e.g., `floor_slabs` or `walls_with_openings`). These are evidence against the observed case, not general rules.
- **Tool Order**: The sequence of tools is critical. For example, `split_intersections` must precede `weld_endpoints`, and `trace_rooms` must precede `build_floor_slabs`.
- **Inventory Constraints**: Reusing completed outputs is allowed, but repeating tools (e.g., `build_floor_slabs`) is invalid and voids the candidate.

## Example Workflow
1. `stitch_sheets` → `assembled_plan`  
2. `extract_wall_axes` → `wall_axes`  
3. `split_intersections` → `split_axes`  
4. `weld_endpoints` → `wall_network`  
5. `build_wall_footprints` → `wall_footprints`  
6. `trace_rooms` → `room_boundaries`  
7. `resolve_door_positions` → `door_positions`  
8. `build_floor_slabs` → `floor_slabs`  
9. `extrude_walls` → `wall_solids`  
10. `cut_openings` → `walls_with_openings`  
11. `publish` → complete_model
```