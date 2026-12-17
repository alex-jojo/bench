

```markdown
# FP04 Task Skill: Complete Model Assembly Workflow

## Application Procedure
1. **Assemble Plan**: Use `stitch_sheets` to produce `assembled_plan` (required for all subsequent steps).
2. **Calibrate Mosaic**: Execute `calibrate_mosaic` to generate `metric_mosaic` (aligns fragments for coordinate consistency).
3. **Extract Wall Axes**: Run `extract_wall_axes` to produce `wall_axes`.
4. **Split Intersections**: Apply `split_intersections` to create `split_axes` (required for wall network formation).
5. **Weld Endpoints**: Use `weld_endpoints` to generate `wall_network` (coherent wall structure).
6. **Trace Rooms**: Execute `trace_rooms` to produce `room_boundaries` (defines room enclosures).
7. **Build Floor Slabs**: Run `build_floor_slabs` to generate `floor_slabs` (requires `room_boundaries` and `wall_network`).
8. **Extrude Walls**: Apply `extrude_walls` to create `wall_solids` (full-height walls).
9. **Resolve Door Positions**: Use `resolve_door_positions` to produce `door_positions` (requires `assembled_plan` and `wall_solids`).
10. **Cut Openings**: Execute `cut_openings` to generate `walls_with_openings` (requires `door_positions` and `wall_solids`).
11. **Publish**: Submit using `publish` only when all deliverables (`floor_slabs`, `walls_with_openings`, `room_boundaries`, `metric_mosaic`) are confirmed in inventory.

## Conditional Rules
- **Calibration Precedence**: `calibrate_mosaic` must precede `resolve_door_positions` to ensure coordinate alignment.
- **Wall Network Dependency**: `resolve_door_positions` depends on `weld_endpoints` (which requires `split_intersections` and `extract_wall_axes`).
- **Assembled Plan Foundation**: `assembled_plan` is a prerequisite for `trace_rooms`, `resolve_door_positions`, and `cut_openings`.
- **Floor Slab Sequence**: `build_floor_slabs` must follow `trace_rooms` and `weld_endpoints` to ensure room boundaries align with wall networks.
- **Wall Solids Requirement**: `cut_openings` and `resolve_door_positions` require `wall_solids` (produced by `extrude_walls`).
- **Submission Condition**: `publish` is valid only when `floor_slabs`, `walls_with_openings`, `room_boundaries`, and `metric_mosaic` are all present.

## Unresolved Cases
- **Alternative Calibration Paths**: Could `calibrate_east_sheet`/`calibrate_west_sheet` replace `calibrate_mosaic` without compromising outcomes? Not tested.
- **Parallel Processing**: Might `trace_rooms` and `split_intersections` interact in ways not observed? Unverified.
- **Tool Redundancy**: Could `build_wall_footprints` or `split_intersections` be omitted if wall geometry is pre-defined? Not tested.
- **Door Position Independence**: Is `resolve_door_positions` strictly required for `cut_openings`, or could door placements be inferred from `wall_axes`? Evidence rules this out in this instance.
- **Floor Slab Alternatives**: Could `floor_slabs` be generated without `room_boundaries` if floor layout is pre-defined? Not tested.

## Notes
- **Inventory Integrity**: Reuse only confirmed outputs; repeating processing or using unprocessed source sheets voids the candidate.
- **Work Unit Constraints**: Ensure sufficient work units for critical steps (e.g., `cut_openings` and `build_floor_slabs`).
- **Failure Handling**: A failed submission only invalidates the observed case; unresolved conflicts must be flagged for further analysis.
```