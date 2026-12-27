

```markdown
# Skill: Complete Work Order for Architectural Deliverables

## Application Procedure

1. **Inspect Inventory**  
   - Use the `inspect` tool to confirm starting_stock and available_outputs.  
   - Identify required deliverables (e.g., `floor_slabs`, `walls_with_openings`, `door_positions`, `complete_model`).  

2. **Calibrate Fragments**  
   - If `east_metric` or `west_metric` are **not** in starting_stock, execute `calibrate_east_sheet` or `calibrate_west_sheet`.  
   - If `east_metric` or `west_metric` are **present**, skip calibration.  

3. **Stitch Sheets**  
   - Execute `stitch_sheets` to produce `assembled_plan` if not already in starting_stock.  

4. **Extract Wall Axes**  
   - Execute `extract_wall_axes` if `wall_axes` are **not** in starting_stock.  

5. **Split Intersections**  
   - Execute `split_intersections` to produce `split_axes` if not already in inventory.  

6. **Weld Endpoints**  
   - Execute `weld_endpoints` to generate `wall_network`.  

7. **Trace Rooms**  
   - Execute `trace_rooms` to produce `room_boundaries`.  

8. **Resolve Door Positions**  
   - Execute `resolve_door_positions` if `door_positions` are **not** in inventory.  
   - Requires `wall_axes` and `split_axes` to be available.  

9. **Extrude Walls**  
   - Execute `extrude_walls` to generate `wall_solids` if not already in inventory.  

10. **Cut Openings**  
    - Execute `cut_openings` if `walls_with_openings` are **not** in inventory.  
    - Requires `wall_solids` and `door_positions`.  

11. **Build Floor Slabs**  
    - Execute `build_floor_slabs` if `floor_slabs` are **not** in inventory.  
    - Requires `room_boundaries` and `wall_network`.  

12. **Publish**  
    - Execute `publish` **only** when all required artifacts (e.g., `floor_slabs`, `walls_with_openings`, `door_positions`) are confirmed in inventory.  

---

## Conditional Rules

- **`build_floor_slabs`** must be executed if the deliverable requires `floor_slabs`.  
- **`cut_openings`** is mandatory for `walls_with_openings`; skipping it voids the deliverable.  
- **`resolve_door_positions`** is required for `door_positions`; alternatives (e.g., deriving from `assembled_plan`) are untested and invalid.  
- **`calibrate_east_sheet`/`calibrate_west_sheet`** are optional if `east_metric`/`west_metric` are in starting_stock.  
- **`stitch_sheets`** is optional if `assembled_plan` is already in starting_stock.  
- **`split_intersections`** is optional if `wall_axes` are pre-existing but `split_axes` are required for `resolve_door_positions`.  

---

## Unresolved Cases

1. **Calibrate Mosaic vs. Stitch Sheets**  
   - If `assembled_plan` is in starting_stock, `stitch_sheets` is optional. However, `calibrate_mosaic` (producing `metric_mosaic`) is not required for `complete_model` unless explicitly needed for calibration.  

2. **Alternative Paths for `walls_with_openings`**  
   - The trajectory may omit `cut_openings` if `walls_with_openings` is derived from `wall_solids` via untested methods, but this is not supported by the tools or observations.  

3. **Order of `split_intersections` and `weld_endpoints`**  
   - While `split_intersections` precedes `weld_endpoints` in some trajectories, the rules permit reordering independent operations as long as dependencies (e.g., `split_axes` for `resolve_door_positions`) are met.  

4. **`door_positions` from `room_boundaries`**  
   - The trajectory explicitly uses `wall_axes` and `split_axes` for `resolve_door_positions`, but deriving `door_positions` from `room_boundaries` is untested and invalid.  

---

## Key Dependencies

- `walls_with_openings` requires `cut_openings` (no alternative tools).  
- `door_positions` requires `resolve_door_positions` (no alternative tools).  
- `floor_slabs` requires `build_floor_slabs` (no alternative tools).  
- `complete_model` depends on all required outputs being in inventory at submission.  

This skill ensures all critical steps are executed in the correct order, with flexibility to reuse starting_stock where applicable. Conflicts are resolved by checking inventory conditions and precedence rules. Unresolved cases are noted for future exploration.  
```