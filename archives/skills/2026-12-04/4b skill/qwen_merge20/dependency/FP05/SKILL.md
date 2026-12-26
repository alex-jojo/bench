

```markdown
# Skill: Assembling and Validating a Floor-Plan Model

## Application Procedure
1. **Prepare Wall Structure**  
   - Execute `extract_wall_axes` to define wall geometry.  
   - Use `split_intersections` to split axes at crossings.  
   - Run `weld_endpoints` to create a coherent wall network.  
   - Apply `build_wall_footprints` to generate wall footprints.  
   - Extrude walls with `extrude_walls` to produce `wall_solids`.  

2. **Resolve Door Positions**  
   - Confirm `wall_axes` and `split_axes` are available.  
   - Execute `resolve_door_positions` to locate door openings in model coordinates.  
   - Ensure `door_positions` is in `available_outputs` before proceeding.  

3. **Create Walls with Openings**  
   - Use `cut_openings` to cut scheduled openings in `wall_solids`, producing `walls_with_openings`.  
   - Verify `walls_with_openings` is confirmed in the inventory.  

4. **Trace Rooms and Define Boundaries**  
   - Run `trace_rooms` to identify room boundaries.  
   - Ensure `room_boundaries` are in `available_outputs`.  

5. **Generate Floor Slabs**  
   - Execute `build_floor_slabs` using `wall_network` and `room_boundaries`.  
   - Confirm `floor_slabs` are in the inventory.  

6. **Finalize Model**  
   - If `assembled_plan` is in starting stock, skip `stitch_sheets`.  
   - If `calibrate_east_sheet` or `calibrate_west_sheet` are not required, skip calibration.  
   - Use `publish` only when all required artifacts (`floor_slabs`, `walls_with_openings`, `door_positions`, etc.) are confirmed in `available_outputs`.  

---

## Conditional Rules
- **Publication Requirements**:  
  - `publish` is valid **only** if all deliverables (`floor_slabs`, `walls_with_openings`, `door_positions`, `assembled_plan`) are confirmed in `available_outputs`.  
  - Missing `floor_slabs` (from unexecuted `build_floor_slabs`) or `walls_with_openings` (from unexecuted `cut_openings`) voids the candidate.  

- **Tool Dependencies**:  
  - `resolve_door_positions` requires `wall_axes` and `split_axes`.  
  - `build_floor_slabs` depends on `wall_network` and `room_boundaries`.  
  - `cut_openings` is mandatory for `walls_with_openings`.  

- **Single-Use Processing**:  
  - Repeating completed tools (e.g., `split_intersections`, `weld_endpoints`) voids the candidate.  
  - Skipping `resolve_door_positions` or `cut_openings` results in missing outputs and failed publication.  

---

## Resolved Cases
- **Door Positions**: Must be explicitly generated via `resolve_door_positions` (no alternative derivation from `assembled_plan` or `wall_network`).  
- **Floor Slabs**: Require `build_floor_slabs` after `wall_network` and `room_boundaries`.  
- **Walls with Openings**: Mandate `cut_openings` after `extrude_walls` and `resolve_door_positions`.  
- **Calibration**: Only needed if `assembled_plan` is not pre-existing (e.g., `calibrate_mosaic` may be optional).  

---

## Unresolved Cases
- **Door Positions Alternative**: Could `door_positions` be inferred from `assembled_plan` or `wall_network` without `resolve_door_positions`?  
- **Floor Slabs Order**: Could `build_floor_slabs` be applied before `trace_rooms` (room boundaries)?  
- **Walls with Openings Alternative**: Could `walls_with_openings` be generated via `wall_solids` without `cut_openings`?  
- **Calibration Necessity**: Is `calibrate_east_sheet` or `calibrate_west_sheet` required if `assembled_plan` is pre-existing?  

---

## Notes
- **Work Unit Constraints**: Ensure sufficient work units for critical steps (e.g., `build_floor_slabs`, `cut_openings`).  
- **Inventory Reuse**: Reuse `assembled_plan` and `wall_network` where applicable to avoid redundant processing.  
- **Conflict Resolution**: If multiple paths exist (e.g., `stitch_sheets` vs. `assembled_plan`), prioritize the workflow that aligns with the trajectory’s confirmed outputs.  
```