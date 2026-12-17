

```markdown
# FP09 Floor-Plan Model Construction Skill

## Application Procedure
1. **Calibrate Fragments**: Execute `calibrate_east_sheet` and `calibrate_west_sheet` to generate `east_metric` and `west_metric`.  
2. **Assemble Plan**: Use `stitch_sheets` to combine fragments into `assembled_plan`.  
3. **Extract Wall Axes**: Run `extract_wall_axes` to produce `wall_axes`.  
4. **Split Intersections**: Use `split_intersections` to generate `split_axes`.  
5. **Weld Endpoints**: Execute `weld_endpoints` to create `wall_network`.  
6. **Trace Rooms**: Run `trace_rooms` to produce `room_boundaries`.  
7. **Build Floor Slabs**: Use `build_floor_slabs` with `room_boundaries` to generate `floor_slabs`.  
8. **Extrude Walls**: Execute `extrude_walls` to create `wall_solids`.  
9. **Resolve Door Positions**: Use `resolve_door_positions` (requires `wall_network`) to produce `door_positions`.  
10. **Cut Openings**: Run `cut_openings` (requires `wall_solids` and `door_positions`) to generate `walls_with_openings`.  
11. **Publish**: Use `publish` only when all required outputs (`floor_slabs`, `walls_with_openings`, `assembled_plan`) are confirmed in inventory.

---

## Conditional Rules
- **Dependency Chain**:  
  - `resolve_door_positions` **requires** `wall_network` (produced by `weld_endpoints`).  
  - `cut_openings` **requires** `wall_solids` (produced by `extrude_walls`) and `door_positions` (produced by `resolve_door_positions`).  
  - `build_floor_slabs` **requires** `room_boundaries` (produced by `trace_rooms`), which depends on `wall_network` (from `weld_endpoints`).  

- **Order Constraints**:  
  - `weld_endpoints` must precede `resolve_door_positions`.  
  - `extrude_walls` must precede `cut_openings`.  
  - `trace_rooms` must precede `build_floor_slabs`.  

- **Inventory Validation**:  
  - `publish` is valid **only** when `floor_slabs`, `walls_with_openings`, and `assembled_plan` are confirmed in inventory.  
  - Reusing completed tools (e.g., `extrude_walls`) is invalid and voids the workflow.  

---

## Unresolved Cases
- **Alternative Input for Door Positions**:  
  - Could `resolve_door_positions` accept `wall_solids` instead of `wall_network`?  
  - **Uncertain**: Evidence from R01 and R07 confirms `wall_network` is required, but untested alternatives (e.g., `wall_solids`) are not ruled out.  

- **Skipping Wall Footprints**:  
  - Is `build_wall_footprints` required for `extrude_walls`?  
  - **Uncertain**: Trajectory R16 skips `build_wall_footprints` and uses `wall_network` directly, but this may depend on starting_stock.  

- **Calibration Redundancy**:  
  - Could `calibrate_mosaic` replace `calibrate_east_sheet`/`calibrate_west_sheet`?  
  - **Uncertain**: R02 and R09 confirm fragment calibration is required, but untested if pre-calibrated fragments (e.g., `east_metric`) could bypass this.  

---

## Notes
- **Critical Dependencies**:  
  - `wall_network` is mandatory for `resolve_door_positions` and `trace_rooms`.  
  - `wall_solids` is mandatory for `cut_openings`.  
- **Failure Scenarios**:  
  - Missing `floor_slabs` or `walls_with_openings` invalidates `publish` (as seen in R03, R04).  
  - Repeating tools (e.g., `extrude_walls`) voids the workflow.  
- **Generalization**:  
  - This skill applies to FP09’s starting_stock and deliverable (`complete_model`). Variations (e.g., omitting floors) may require adjustments.  
```