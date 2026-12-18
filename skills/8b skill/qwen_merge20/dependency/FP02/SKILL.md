

```markdown
# Floor-Plan Model Construction Skill (FP02)

## Application Procedure
1. **Initialize Inventory**: Confirm starting_stock includes `assembled_plan`, `metric_mosaic`, `split_axes`, `wall_axes`, `wall_network`, and `room_boundaries`.  
2. **Build Wall Footprints**: Execute `build_wall_footprints` to produce `wall_footprints`.  
3. **Extrude Walls**: Use `extrude_walls` on `wall_footprints` to generate `wall_solids`.  
4. **Resolve Door Positions**: Apply `resolve_door_positions` to determine `door_positions` using `wall_network` (from `split_intersections`/`weld_endpoints`).  
5. **Cut Openings**: Use `cut_openings` with `wall_solids` and `door_positions` to create `walls_with_openings`.  
6. **Trace Rooms**: Execute `trace_rooms` on `walls_with_openings` to derive `room_boundaries`.  
7. **Build Floor Slabs**: Run `build_floor_slabs` using `room_boundaries` to produce `floor_slabs`.  
8. **Publish**: Submit via `publish` only if all outputs (`assembled_plan`, `metric_mosaic`, `walls_with_openings`, `room_boundaries`, `floor_slabs`) are present.  

## Conditional Rules
- **Wall Network Dependency**: `resolve_door_positions` requires `wall_network` (produced by `split_intersections`/`weld_endpoints`).  
- **Order of Operations**:  
  - `cut_openings` must follow `extrude_walls` and `resolve_door_positions`.  
  - `build_floor_slabs` depends on `room_boundaries` from `trace_rooms`, which requires `walls_with_openings`.  
- **Tool Specificity**:  
  - `build_floor_slabs` is the sole producer of `floor_slabs`.  
  - `cut_openings` requires explicit `door_positions` and `wall_solids`.  
- **Inventory Completeness**:  
  - `publish` is invalid if `floor_slabs` or `walls_with_openings` are missing.  
  - `resolve_door_positions` cannot execute without `wall_solids`.  

## Unresolved Cases
1. **Alternative Paths**:  
   - Could `walls_with_openings` be generated without `resolve_door_positions` (e.g., via geometric inference)? Evidence does not confirm this.  
   - Might `split_intersections`/`weld_endpoints` be skipped if `wall_network` is pre-existing? Trajectory R01/R06 suggest these steps are critical in this instance.  
2. **Tool Reordering**:  
   - Is `calibrate_mosaic` optional if `assembled_plan` is present? Trajectory R01 shows it was executed despite starting stock including `assembled_plan`.  
3. **Missing Prerequisites**:  
   - If `wall_solids` are absent, `cut_openings` and `resolve_door_positions` fail.  
   - If `room_boundaries` are missing, `build_floor_slabs` is invalid.  

## Preserved Alternatives
- **Pre-Existing Outputs**: If `walls_with_openings` or `room_boundaries` are in starting_stock, steps 5 or 6 may be skipped.  
- **Calibration Tools**: `calibrate_east_sheet`/`calibrate_west_sheet` are not tested in this instance but may be required for other workflows.  

## Citation
- **Validated Sequence**: Trajectory R06/R12/R17 confirm the sequence `build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings → trace_rooms → build_floor_slabs → publish`.  
- **Failure Evidence**: R03/R15/R19 show publication rejection due to missing `walls_with_openings`/`floor_slabs`, confirming their necessity.  
```