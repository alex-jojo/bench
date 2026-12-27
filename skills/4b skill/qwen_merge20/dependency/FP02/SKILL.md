

```markdown
# Skill: Complete Floor-Plan Model with Required Artifacts

## Application Procedure
1. **Calibrate Mosaic**: Use `calibrate_mosaic` to align fragments (e.g., `assembled_plan` and `metric_mosaic`) before resolving door positions. This ensures calibration of the assembled drawing.
2. **Extract Wall Axes**: Run `extract_wall_axes` to define the structural framework for wall axes.
3. **Split Intersections**: Execute `split_intersections` to split axes at crossings and junctions, producing `split_axes`.
4. **Weld Endpoints**: Use `weld_endpoints` to join coincident endpoints into a wall network (`wall_network`).
5. **Resolve Door Positions**: Apply `resolve_door_positions` to locate scheduled openings in model coordinates, requiring `wall_axes` and `split_axes`.
6. **Build Wall Footprints**: Execute `build_wall_footprints` to generate wall footprints (`wall_footprints`).
7. **Extrude Walls**: Run `extrude_walls` to create full-height wall solids (`wall_solids`).
8. **Cut Openings**: Use `cut_openings` to cut scheduled openings in wall solids, producing `walls_with_openings`. This is critical for the deliverable `complete_model`.
9. **Trace Rooms**: Execute `trace_rooms` to identify room boundaries (`room_boundaries`), which are prerequisites for `build_floor_slabs`.
10. **Build Floor Slabs**: Run `build_floor_slabs` to generate `floor_slabs`, which is required for the deliverable.
11. **Publish**: Use `publish` only when all required artifacts (`floor_slabs`, `walls_with_openings`, `room_boundaries`, and `door_positions`) are confirmed in the inventory.

## Conditional Rules
- **Calibration**: If `assembled_plan` and `metric_mosaic` are available in the starting stock, `calibrate_mosaic` is sufficient. However, fragment-specific calibrations (`calibrate_east_sheet`, `calibrate_west_sheet`) are not required unless explicitly needed.
- **Wall Axes and Split Axes**: `extract_wall_axes` and `split_intersections` are prerequisites for `resolve_door_positions`. Skipping these voids the candidate.
- **Weld Endpoints**: `weld_endpoints` ensures coherent wall networks, which are critical for accurate door placement and subsequent steps.
- **Cut Openings**: Must be executed after `extrude_walls` and `resolve_door_positions` to produce `walls_with_openings`. Skipping this step results in publication rejection.
- **Build Floor Slabs**: Required to generate `floor_slabs`. Skipping this step voids the candidate, as no other tool produces this output.
- **Trace Rooms**: Required to generate `room_boundaries`, which are prerequisites for `build_floor_slabs`. Skipping this step voids the candidate.

## Resolved Cases
- **Calibrate Mosaic**: Confirmed as sufficient for alignment, as `assembled_plan` and `metric_mosaic` are available.
- **Build Floor Slabs**: Explicitly required, as no other tool produces `floor_slabs`.
- **Cut Openings**: Critical for `walls_with_openings`, which is a required component of `complete_model`.
- **Resolve Door Positions**: Requires `wall_axes` and `split_axes`, which are derived from prior steps.

## Unresolved Cases
- **Alternative Calibration**: The possibility of using fragment-specific calibrations (`calibrate_east_sheet`, `calibrate_west_sheet`) to achieve the same result as `calibrate_mosaic` remains untested.
- **Bypassing Steps**: Whether `split_intersections` or `weld_endpoints` can be omitted if `split_axes` or `wall_network` are already available in the starting stock is unverified.
- **Alternative Paths for `walls_with_openings`**: The possibility of deriving `walls_with_openings` without `cut_openings` (e.g., via direct modification of `wall_solids`) is untested.

## Key Dependencies
- **`calibrate_mosaic`** → **`assembled_plan`**, **`metric_mosaic`**
- **`extract_wall_axes`** → **`wall_axes`**
- **`split_intersections`** → **`split_axes`**
- **`weld_endpoints`** → **`wall_network`**
- **`resolve_door_positions`** → **`door_positions`**
- **`build_wall_footprints`** → **`wall_footprints`**
- **`extrude_walls`** → **`wall_solids`**
- **`cut_openings`** → **`walls_with_openings`**
- **`trace_rooms`** → **`room_boundaries`**
- **`build_floor_slabs`** → **`floor_slabs`**

## Final Notes
- **Single-Use Processing**: All steps must be executed once. Repeating or omitting required operations voids the candidate.
- **Publication Conditions**: `publish` is only valid when all required artifacts (`floor_slabs`, `walls_with_openings`, `room_boundaries`, `door_positions`) are confirmed in the inventory.
- **Inventory Reuse**: Starting outputs (e.g., `assembled_plan`, `metric_mosaic`, `wall_axes`) are reused to avoid redundant processing.
```