

```markdown
# Skill: Complete Model Assembly and Validation

## Application Procedure
1. **Calibrate Fragments**: Use `calibrate_east_sheet` and `calibrate_west_sheet` to produce `east_metric` and `west_metric` from starting stock.
2. **Stitch Sheets**: Execute `stitch_sheets` to generate `assembled_plan` using `east_metric` and `west_metric`.
3. **Extract Wall Axes**: Run `extract_wall_axes` to produce `wall_axes` for wall network construction.
4. **Split Intersections**: Apply `split_intersections` to generate `split_axes` for axis refinement.
5. **Weld Endpoints**: Use `weld_endpoints` to create `wall_network` from `split_axes`.
6. **Build Wall Footprints**: Execute `build_wall_footprints` to generate `wall_footprints` (optional for `floor_slabs`).
7. **Trace Rooms**: Run `trace_rooms` to produce `room_boundaries` for floor slab generation.
8. **Extrude Walls**: Apply `extrude_walls` to generate `wall_solids` (required for `walls_with_openings`).
9. **Resolve Door Positions**: Execute `resolve_door_positions` to produce `door_positions` (critical for `walls_with_openings`).
10. **Cut Openings**: Run `cut_openings` on `wall_solids` and `door_positions` to generate `walls_with_openings` (required for `complete_model`).
11. **Build Floor Slabs**: Use `build_floor_slabs` with `room_boundaries` to produce `floor_slabs` (required for `complete_model`).
12. **Calibrate Mosaic**: Execute `calibrate_mosaic` to generate `metric_mosaic` (required for `complete_model`).
13. **Publish**: Submit the deliverable only when all required artifacts (`floor_slabs`, `walls_with_openings`, `metric_mosaic`) are confirmed in the inventory.

## Conditional Rules
- **Door Positions**: `resolve_door_positions` is mandatory for `door_positions`. Skipping this step voids the candidate, as `door_positions` is a required artifact for `walls_with_openings`.
- **Walls with Openings**: `cut_openings` must be executed after `extrude_walls` and `resolve_door_positions`. Missing this step results in `walls_with_openings` being absent, leading to publication rejection.
- **Floor Slabs**: `build_floor_slabs` is required for `floor_slabs`. Skipping this step voids the candidate, as `floor_slabs` is a required artifact for `complete_model`.
- **Calibrate Mosaic**: `calibrate_mosaic` is mandatory for `metric_mosaic`. Skipping this step results in `complete_model` rejection, even if other artifacts are present.
- **Single-Use Processing**: Repeating completed operations (e.g., `stitch_sheets` again) voids the candidate. All steps must be executed once and only once.
- **Dependency Chain**: `split_intersections` → `weld_endpoints` → `resolve_door_positions` → `cut_openings` must occur in sequence to generate `walls_with_openings`. Skipping any step in this chain voids the candidate.

## Resolved Cases
- **Door Positions**: Must be generated via `resolve_door_positions`. No other tool produces `door_positions`.
- **Walls with Openings**: Must be generated via `cut_openings` on `wall_solids` and `door_positions`.
- **Floor Slabs**: Must be generated via `build_floor_slabs` using `room_boundaries`.
- **Complete Model**: Requires `floor_slabs`, `walls_with_openings`, and `metric_mosaic`. Missing any of these voids the candidate.

## Unresolved Cases
- **Alternative Door Positioning**: Could `trace_rooms` or `wall_axes` indirectly infer door positions without `resolve_door_positions`? Evidence does not confirm or refute this.
- **Alternative Wall Construction**: Could `wall_axes` or `wall_network` replace `extrude_walls` for generating `wall_solids`? No tool other than `extrude_walls` produces `wall_solids`.
- **Calibrate Mosaic**: Could `assembled_plan` or `split_axes` replace `calibrate_mosaic` for `metric_mosaic`? No tool other than `calibrate_mosaic` produces `metric_mosaic`.

## Notes
- **Starting Stock**: Reuse `east_metric`, `west_metric`, and `assembled_plan` as needed.
- **Work Units**: Each processing step consumes 1 work unit. Ensure sufficient units are available for all required steps.
- **Publication**: Only submit when all required artifacts are confirmed in the inventory. Failed submissions are treated as evidence against the observed case only.
```