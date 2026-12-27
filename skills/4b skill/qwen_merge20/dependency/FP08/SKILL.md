

```markdown
# FP08: Construct Complete Floor-Plan Model

## Application Procedure
1. **Initialize Inventory**: Start with `assembled_plan` and `metric_mosaic` from `starting_stock`.
2. **Extract Wall Axes**: Use `extract_wall_axes` to generate `wall_axes`.
3. **Split Intersections**: Apply `split_intersections` to produce `split_axes`.
4. **Weld Endpoints**: Execute `weld_endpoints` to create `wall_network`.
5. **Build Wall Footprints**: Use `build_wall_footprints` to generate `wall_footprints`.
6. **Trace Rooms**: Run `trace_rooms` to produce `room_boundaries`.
7. **Build Floor Slabs**: Execute `build_floor_slabs` to generate `floor_slabs`.
8. **Resolve Door Positions**: Apply `resolve_door_positions` to locate `door_positions`.
9. **Cut Openings**: Use `cut_openings` to create `walls_with_openings`.
10. **Publish**: Submit the final deliverable only when all required artifacts (`floor_slabs`, `walls_with_openings`, `assembled_plan`, `metric_mosaic`) are confirmed in the inventory.

## Conditional Rules
- **`resolve_door_positions`**: Required before `cut_openings`. If missing, `walls_with_openings` cannot be generated, leading to publication rejection.
- **`build_floor_slabs`**: Required for `floor_slabs`. If skipped, `publish` fails despite successful intermediate steps.
- **`cut_openings`**: Mandatory for `walls_with_openings`. Missing this step voids the candidate and ends the order.
- **`trace_rooms`**: Critical for `room_boundaries`, which are prerequisites for `build_floor_slabs` and `resolve_door_positions`.
- **`weld_endpoints`**: Ensures coherent wall connections, required for `cut_openings` to function correctly.
- **`split_intersections`**: Necessary for axis alignment, which supports `resolve_door_positions`.

## Supported Cases
- **Successful Workflow**: `extract_wall_axes → split_intersections → weld_endpoints → build_wall_footprints → trace_rooms → build_floor_slabs → resolve_door_positions → cut_openings → publish` produces `complete_model` with `task_success: true`.
- **Failed Workflow**: Omitting `cut_openings` or `resolve_door_positions` results in `publish` rejection, as `walls_with_openings` or `door_positions` are missing.
- **Calibration**: If `assembled_plan` and `metric_mosaic` are present, calibration tools (`calibrate_east_sheet`, `calibrate_west_sheet`, `calibrate_mosaic`) are not required.

## Unresolved Cases
- **Geometric Dependency**: The exact relationship between `wall_axes` and `door_positions` is unspecified, though `resolve_door_positions` is the only tool producing `door_positions`.
- **Alternative Paths**: No evidence confirms whether `cut_openings` can be applied directly to `wall_axes` instead of `wall_solids`, or if `stitch_sheets` could replace `build_floor_slabs` when `assembled_plan` is present.

## Exceptions
- **Single-Use Processing**: Repeating completed steps (e.g., `weld_endpoints`) or using missing inputs voids the candidate. For example, reapplying `cut_openings` after `walls_with_openings` is invalid.
- **Publication Requirements**: `publish` is only valid when all artifacts (`floor_slabs`, `walls_with_openings`, `assembled_plan`, `metric_mosaic`) are confirmed in the inventory. Missing any results in rejection.

## Notes
- **Work Unit Constraints**: Ensure no redundant steps are performed. For example, `build_floor_slabs` must be executed once, as repeating it voids the candidate.
- **Order Sensitivity**: The sequence `trace_rooms → resolve_door_positions → cut_openings` is critical for `walls_with_openings`. Reordering these steps may fail validation.
- **Inventory Management**: Always check `available_outputs` after each step to confirm required artifacts are present before proceeding.

This skill synthesizes the validated workflows from the sources, ensuring all dependencies are addressed while respecting the constraints and unresolved cases outlined in the instance.
```