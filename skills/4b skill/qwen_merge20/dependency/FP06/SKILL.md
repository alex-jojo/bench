

```markdown
# Skill: Complete Model Assembly for FP06

## Application Procedure
1. **Initialize Inventory**: Start with `starting_stock` outputs including `assembled_plan`, `metric_mosaic`, `source_sheets`, `wall_axes`, `split_axes`, and `wall_network`.
2. **Resolve Door Positions**:
   - Execute `resolve_door_positions` to generate `door_positions` if not already in inventory.
   - This is critical for subsequent steps like `cut_openings`.
3. **Extrude Walls**:
   - Use `extrude_walls` to create `wall_solids` from `wall_network` (from starting stock or prior steps).
4. **Cut Openings**:
   - Apply `cut_openings` to `wall_solids` using `door_positions` to produce `walls_with_openings`.
   - **Precondition**: Ensure `wall_solids` and `door_positions` are confirmed in inventory.
5. **Trace Rooms**:
   - Run `trace_rooms` to generate `room_boundaries` for floor slab alignment.
6. **Build Floor Slabs**:
   - Execute `build_floor_slabs` to create `floor_slabs` if not already in inventory.
   - **Precondition**: Ensure `room_boundaries` (from `trace_rooms`) and `wall_network` (from starting stock) are confirmed.
7. **Publish**:
   - Use `publish` only when all required artifacts (`floor_slabs`, `walls_with_openings`, `room_boundaries`, `assembled_plan`, `metric_mosaic`) are confirmed in inventory.

## Conditional Rules
- **Door Positions**:
  - If `door_positions` is missing, execute `resolve_door_positions` before `cut_openings`.
  - If `door_positions` is present in starting stock, skip `resolve_door_positions` but verify it is confirmed in inventory.
- **Floor Slabs**:
  - If `floor_slabs` is not in starting stock, execute `build_floor_slabs` after `trace_rooms` completes.
  - If `floor_slabs` is in starting stock, skip `build_floor_slabs` but ensure it is confirmed in inventory.
- **Walls With Openings**:
  - Must be generated via `cut_openings` after `extrude_walls` and `resolve_door_positions`.
  - If `walls_with_openings` is missing, the `publish` step will fail.
- **Wall Solids**:
  - Required for `cut_openings`. If `wall_solids` is not generated (e.g., `extrude_walls` skipped), `cut_openings` fails.
- **Calibration**:
  - `calibrate_mosaic` is sufficient for the deliverable; `calibrate_east_sheet` and `calibrate_west_sheet` are not required if `metric_mosaic` is in starting stock.

## Resolved Cases
- **Door Positions**: Explicitly generated via `resolve_door_positions` when missing. No alternative tools produce `door_positions`.
- **Floor Slabs**: Must be generated via `build_floor_slabs` if not in starting stock. Skipping this step voids the candidate.
- **Walls With Openings**: Only generated via `cut_openings` after `extrude_walls` and `resolve_door_positions`.

## Unresolved Cases
- **Alternative Paths for Floor Slabs**: Could `floor_slabs` be derived from `room_boundaries` or `wall_network` without `build_floor_slabs`? Evidence does not confirm or deny this.
- **Alternative Paths for Walls With Openings**: Could `cut_openings` be applied directly to `wall_axes` or `split_axes` instead of `wall_solids`? The trajectory assumes `wall_solids` as input, but this is untested.
- **Order of Operations**: Could `trace_rooms` be executed before `build_floor_slabs` without affecting the final deliverable? The trajectory includes both steps in order, but alternative sequences are not ruled out.

## Key Dependencies
- `resolve_door_positions` → `cut_openings` → `walls_with_openings`
- `trace_rooms` → `build_floor_slabs` → `floor_slabs`
- `wall_network` (from starting stock) → `extrude_walls` → `wall_solids` → `cut_openings`

## Failure Conditions
- **Missing `door_positions`**: `cut_openings` fails, leading to `publish` rejection.
- **Missing `floor_slabs`**: `publish` fails if `build_floor_slabs` was not executed or its output is not confirmed.
- **Missing `wall_solids`**: `cut_openings` fails, invalidating `walls_with_openings`.

## Notes
- All steps must be executed once; repeating completed steps voids the candidate.
- The `publish` tool is only valid when all required artifacts are confirmed in the inventory.
- Starting stock includes `assembled_plan`, `metric_mosaic`, and `wall_network`, which may reduce the need for additional calibration or stitching steps.
```