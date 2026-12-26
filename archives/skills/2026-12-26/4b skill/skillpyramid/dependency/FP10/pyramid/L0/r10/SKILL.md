---
name: dependency-fp10-r10
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory establishes that resolving door positions (`resolve_door_positions`) and tracing rooms (`trace_rooms`) are prerequisites for generating floor slabs (`build_floor_slabs`) and wall footprints (`build_wall_footprints`), which in turn enable the creation of wall solids (`extrude_walls`) and subsequent cutting of openings (`cut_openings`). The successful publication (`publish`) confirms that all required outputs (`floor_slabs`, `wall_solids`, `walls_with_openings`, `door_positions`, etc.) are generated in sequence, ensuring the deliverable is complete.  

**Observed Rules:**  
1. **Order Dependency:** `resolve_door_positions` must precede `trace_rooms`, as `door_positions` is required for `cut_openings` (step 6).  
2. **Single-Use Processing:** Tools like `extrude_walls` (step 5) and `cut_openings` (step 6) cannot be repeated once completed, as their outputs are consumed in subsequent steps.  
3. **Inventory Management:** The `available_outputs` list updates dynamically, reflecting completed processing and confirming that all artifacts are present before submission.  

**Untested Possibility:**  
An alternative workflow could involve using `split_intersections` (step 8 in the tool list) before `extrude_walls` to refine wall axes, though this is not tested in the trajectory.  

**Ruled-Out Possibility:**  
Skipping `trace_rooms` (step 2) would prevent the generation of `room_boundaries`, which are necessary for validating room-floor alignment with `build_floor_slabs` (step 3).  

**Alternative Explanations:**  
- The `assembled_plan` (starting stock) may implicitly provide structural context for wall placement, but its role is not explicitly validated in the trajectory.  
- The `metric_mosaic` (starting stock) could be used for calibration, but the trajectory relies on `calibrate_east_sheet` and `calibrate_west_sheet` (not executed here) for alignment.  

**Conclusion:**  
The trajectory confirms that the sequence of steps as executed is valid, but untested alternatives (e.g., `split_intersections`) or missing steps (e.g., `trace_rooms`) could affect outcomes. The skill is that the correct order of processing ensures all required outputs are generated, enabling successful submission.
