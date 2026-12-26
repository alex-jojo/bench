

```markdown
# Floor-Plan Model Construction Skill

## Application Procedure
1. **Calibrate Fragments**: Execute `calibrate_east_sheet` and `calibrate_west_sheet` to produce `east_metric` and `west_metric`. Use these to create `assembled_plan` via `stitch_sheets`.
2. **Extract Wall Axes**: Run `extract_wall_axes` to generate `wall_axes`.
3. **Split and Weld**: Perform `split_intersections` to create `split_axes`, then `weld_endpoints` to form `wall_network`.
4. **Trace Rooms**: Use `trace_rooms` to identify `room_boundaries`.
5. **Build Floor Slabs**: Execute `build_floor_slabs` using `room_boundaries` as input.
6. **Resolve Door Positions**: Call `resolve_door_positions` after `wall_network` is available to generate `door_positions`.
7. **Extrude Walls**: If `wall_solids` are not present, run `extrude_walls` from `wall_network` (or `build_wall_footprints` if required by inventory).
8. **Cut Openings**: Apply `cut_openings` using `wall_solids` and `door_positions` to produce `walls_with_openings`.
9. **Publish**: Use `publish` only when `floor_slabs` and `walls_with_openings` are confirmed in inventory.

## Conditional Rules
- **Calibration Dependency**: `stitch_sheets` requires both `east_metric` and `west_metric`. Skip if fragments are pre-aligned.
- **Wall Network Formation**: `weld_endpoints` must follow `split_intersections` to ensure `wall_network` integrity.
- **Floor Slab Prerequisite**: `build_floor_slabs` requires `room_boundaries` from `trace_rooms`. Skip if `room_boundaries` exist in starting stock.
- **Door Position Resolution**: `resolve_door_positions` depends on `wall_network`. Skip if `door_positions` are pre-defined.
- **Wall Solids Requirement**: `cut_openings` needs `wall_solids` (via `extrude_walls` or `build_wall_footprints`). Skip if `wall_solids` are already present.
- **Publish Validation**: `publish` is valid only when `floor_slabs` and `walls_with_openings` are both in inventory.

## Unresolved Cases
- **Alternative Wall Construction**: If `wall_network` suffices for extrusion, `build_wall_footprints` may be skipped (per R08). This remains untested in general.
- **Door Position Bypass**: Could `cut_openings` operate without `resolve_door_positions` if door data is pre-defined? Evidence rules this out in FP11.
- **Open-Plan Designs**: `trace_rooms` assumes enclosed rooms. Open-plan designs may bypass this step, but no alternative workflows are documented.
- **Calibration Redundancy**: `calibrate_mosaic` is unused in most trajectories. Its necessity depends on whether `assembled_plan` requires explicit calibration.

## Reservations
- **Tool Redundancy**: `split_intersections` and `weld_endpoints` may be optional if `wall_network` is already sufficient (per R08).
- **Inventory Variability**: Starting stock includes `assembled_plan` and `wall_network` in some cases, reducing the need for calibration steps.
- **Order Flexibility**: `resolve_door_positions` and `cut_openings` must follow `wall_network` and `wall_solids`, but their exact order relative to `trace_rooms` remains untested.

## Citations
- **R01/R07**: Validate `calibrate_east_sheet`, `calibrate_west_sheet`, `stitch_sheets`, `weld_endpoints`, and `build_floor_slabs` as critical steps.
- **R02/R09**: Confirm `build_floor_slabs` and `cut_openings` are mandatory for `complete_model` deliverables.
- **R04/R17**: Demonstrate `resolve_door_positions` must precede `cut_openings` to produce `walls_with_openings`.
- **R05/R18**: Establish `build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings` as a valid sequence for walls with openings.
- **R10/R14**: Highlight the dependency chain `trace_rooms → build_floor_slabs → extrude_walls → cut_openings` for full model completion.
```