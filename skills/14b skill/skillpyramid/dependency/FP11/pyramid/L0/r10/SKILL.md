---
name: dependency-fp11-r10
description: |
  Provisional Skill: Floor-Plan Model Assembly
---

### Provisional Skill: Floor-Plan Model Assembly

**Established Rules from Observations (Trajectory R10):**  
1. **Wall Footprint Construction → Wall Extrusion → Door Positioning → Opening Cut → Submission**  
   - `build_wall_footprints` (step 1) generates `wall_footprints`, a prerequisite for `extrude_walls` (step 2) to produce `wall_solids`.  
   - `resolve_door_positions` (step 3) must precede `cut_openings` (step 4) to define openings in `wall_solids`, yielding `walls_with_openings`.  
   - Submission via `publish` (step 5) succeeds only when `floor_slabs` (from starting_stock) and `walls_with_openings` are confirmed in inventory.  

2. **Irrelevance of Calibration/Fragment Stitching**  
   - `calibrate_east_sheet`, `calibrate_west_sheet`, and `stitch_sheets` were in starting_stock, indicating these steps are **not required** for this task.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Whether `trace_rooms` or `build_floor_slabs` (already in starting_stock) could be reordered or omitted. The trajectory assumes `floor_slabs` is pre-supplied, but its role in the final model is unverified.  
- **Ruled Out:** No need for `split_intersections` or `weld_endpoints` (both in starting_stock), as the wall network and axes were already processed.  

**Alternative Explanations Preserved:**  
- The success of this trajectory does not confirm that `build_wall_footprints` is the **only** valid first step; other operations (e.g., `extract_wall_axes`) might enable alternative paths.  
- The absence of `metric_mosaic` in starting_stock suggests `calibrate_mosaic` might be required for other tasks, but not this one.  

**Applicability:**  
This skill applies to tasks requiring wall-and-floor delivery with openings, given pre-assembled plans and calibrated fragments. Adjustments may be needed if starting_stock differs.
