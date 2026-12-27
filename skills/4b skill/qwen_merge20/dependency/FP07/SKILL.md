

```markdown
# Skill: Floor-Plan Model Assembly and Validation

## Application Procedure
1. **Initialize Inventory**: Start with `assembled_plan`, `east_metric`, `west_metric`, and `split_axes` from starting_stock.
2. **Calibrate Fragments**: 
   - Use `calibrate_east_sheet` and `calibrate_west_sheet` if `east_metric` and `west_metric` are not pre-existing.
   - Use `calibrate_mosaic` if `assembled_plan` requires calibration for final submission.
3. **Stitch Sheets**: 
   - Execute `stitch_sheets` to generate `assembled_plan` if not already present.
4. **Extract Wall Axes**: 
   - Run `extract_wall_axes` to produce `wall_axes`.
5. **Split Intersections**: 
   - Use `split_intersections` to generate `split_axes`.
6. **Weld Endpoints**: 
   - Execute `weld_endpoints` to create `wall_network`.
7. **Build Wall Footprints**: 
   - Run `build_wall_footprints` to produce `wall_footprints`.
8. **Trace Rooms**: 
   - Execute `trace_rooms` to generate `room_boundaries`.
9. **Resolve Door Positions**: 
   - Use `resolve_door_positions` to produce `door_positions` (required for `cut_openings`).
10. **Cut Openings**: 
    - Run `cut_openings` to generate `walls_with_openings` if `door_positions` and `wall_solids` are available.
11. **Build Floor Slabs**: 
    - Execute `build_floor_slabs` to produce `floor_slabs` if `room_boundaries` and `wall_network` are confirmed.
12. **Publish**: 
    - Use `publish` only when all required outputs (`floor_slabs`, `walls_with_openings`, `assembled_plan`) are in confirmed inventory.

## Conditional Rules
- **Floor Slabs**: 
  - `build_floor_slabs` is required to generate `floor_slabs`. If `room_boundaries` and `wall_network` are confirmed, execute this step.
  - If `floor_slabs` is missing, publication fails (as per R01, R08, R15).
- **Walls with Openings**: 
  - `cut_openings` is required to generate `walls_with_openings`. Must be executed after `resolve_door_positions` and `wall_solids` are available.
  - If `walls_with_openings` is missing, publication fails (R02, R04, R05, R07).
- **Door Positions**: 
  - `resolve_door_positions` is required to generate `door_positions`. Must be executed after `wall_network` and `room_boundaries` are confirmed.
  - If `door_positions` is missing, publication fails (R03, R07, R11, R12).
- **Assembled Plan**: 
  - `stitch_sheets` is required to generate `assembled_plan` if not pre-existing. Used for final validation (R01, R19).
- **Calibration**: 
  - `calibrate_east_sheet` and `calibrate_west_sheet` are required if `east_metric` and `west_metric` are not in starting_stock.
  - `calibrate_mosaic` is required if `assembled_plan` needs final calibration (R19).

## Resolved Cases
- **Floor Slabs**: Must be generated via `build_floor_slabs` after `room_boundaries` and `wall_network` (R01, R13, R18).
- **Walls with Openings**: Must be generated via `cut_openings` after `door_positions` and `wall_solids` (R04, R05, R14).
- **Door Positions**: Must be generated via `resolve_door_positions` after `wall_network` and `room_boundaries` (R03, R11, R12).
- **Assembled Plan**: Must be generated via `stitch_sheets` if not pre-existing (R01, R19).

## Unresolved Cases
- **Alternative Path for Floor Slabs**: Could `floor_slabs` be generated from `room_boundaries` alone without `build_floor_slabs`? (R01, R13).
- **Alternative Path for Walls with Openings**: Could `walls_with_openings` be generated without `cut_openings` using `wall_solids` and `door_positions`? (R05, R14).
- **Calibration Necessity**: Is `calibrate_mosaic` required for `assembled_plan` validation? (R19).

## Notes
- All steps are single-use. Repeating any tool voids the candidate (R01, R02).
- Publication is only valid when all required outputs are confirmed in inventory (R02, R08, R10).
- If any required output is missing, publication is rejected (R02, R05, R07).
```