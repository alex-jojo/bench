

```markdown
# Skill: Floor-Plan Model Construction and Submission

## Application Procedure

1. **Initialize Inventory**: Confirm all starting_stock outputs are available.  
2. **Extract Wall Axes**: Use `extract_wall_axes` to generate `wall_axes`.  
3. **Split Intersections**: Run `split_intersections` to produce `split_axes`.  
4. **Weld Endpoints**: Execute `weld_endpoints` to create `wall_network`.  
5. **Resolve Door Positions**: Call `resolve_door_positions` to generate `door_positions` (requires `split_axes` and `wall_network`).  
6. **Trace Rooms**: Use `trace_rooms` to produce `room_boundaries` (requires `wall_network` and `split_axes`).  
7. **Build Floor Slabs**: Run `build_floor_slabs` to generate `floor_slabs` (requires `room_boundaries`).  
8. **Build Wall Footprints**: Execute `build_wall_footprints` to create `wall_footprints`.  
9. **Extrude Walls**: Use `extrude_walls` to generate `wall_solids`.  
10. **Cut Openings**: Call `cut_openings` to produce `walls_with_openings` (requires `wall_solids` and `door_positions`).  
11. **Calibrate Mosaic**: If `metric_mosaic` is in starting_stock, use `calibrate_mosaic` to finalize the assembled plan.  
12. **Stitch Sheets**: If `assembled_plan` is in starting_stock, use `stitch_sheets` to register fragments.  
13. **Publish**: Submit the deliverable only when all required outputs (`floor_slabs`, `walls_with_openings`, `complete_model`) are confirmed in the inventory.

---

## Conditional Rules

- **Door Positions**:  
  - **Must** execute `resolve_door_positions` after `split_intersections` and `weld_endpoints`.  
  - **Calibrate_mosaic** is optional but may be required if `metric_mosaic` is in starting_stock.  

- **Walls with Openings**:  
  - **Must** execute `cut_openings` after `extrude_walls` and `resolve_door_positions`.  
  - **No alternative**: No other tool produces `walls_with_openings`.  

- **Floor Slabs**:  
  - **Must** execute `build_floor_slabs` after `trace_rooms` and `weld_endpoints`.  
  - **No alternative**: `build_floor_slabs` is the only tool to generate `floor_slabs`.  

- **Complete Model**:  
  - **Requires**: `floor_slabs`, `walls_with_openings`, and `assembled_plan` (if present).  
  - **Publish**: Only valid when all artifacts are confirmed in the inventory.  

- **Calibration**:  
  - If `calibrate_east_sheet` or `calibrate_west_sheet` are in starting_stock, use them before `stitch_sheets` to finalize the assembled plan.  

---

## Unresolved Cases

1. **Calibrate_mosaic Necessity**:  
   - Uncertain if `calibrate_mosaic` is strictly required for `door_positions`. Its output (`metric_mosaic`) is included in the final inventory but not tied to `door_positions` in this workflow.  

2. **Alternative Paths for Walls_with_openings**:  
   - No evidence supports alternative methods (e.g., modifying `wall_solids` directly). `cut_openings` is the sole producer of `walls_with_openings`.  

3. **Split_axes and Wall_axes Role**:  
   - Uncertain if `split_axes` or `wall_axes` influence `floor_slabs` or `complete_model` in this workflow.  

4. **Stitch_sheets and Calibration**:  
   - Uncertain if `stitch_sheets` or `calibrate_mosaic` are required for `complete_model` when `assembled_plan` is in starting_stock.  

---

## Conflict Resolution

- **Door Positions vs. Calibration**:  
  - If `calibrate_mosaic` is not used, `door_positions` can still be generated via `resolve_door_positions` as long as `split_intersections` and `weld_endpoints` are executed.  

- **Cut_openings vs. Wall_solids**:  
  - `cut_openings` requires `wall_solids` (from `extrude_walls`). No alternative pathway exists for `walls_with_openings`.  

- **Build_floor_slabs vs. Room_boundaries**:  
  - `build_floor_slabs` is strictly dependent on `room_boundaries` from `trace_rooms`. No alternative inputs are valid.  

---

## Notes on Work Unit Constraints

- **Zero Work Units**: Processing with missing inputs or repeated steps voids the candidate.  
- **Single-Use Processing**: Repeating completed steps (e.g., `extrude_walls`) is invalid.  
- **Publication**: Only valid when all required outputs are confirmed in the inventory.  

This skill ensures the agent follows the necessary steps, handles dependencies, and adheres to the rules while accounting for unresolved cases and potential conflicts.  
```