---
name: dependency-fp10-r14
description: |
  Provisional Skill: Floor-Plan Completion Workflow
---

### Provisional Skill: Floor-Plan Completion Workflow  
**Supported Rules:**  
1. **Trace Rooms First:** `trace_rooms` must precede `build_floor_slabs` and `build_wall_footprints` to establish room boundaries and wall footprints.  
   - *Observation (R14, Step 1):* `room_boundaries` is generated before `floor_slabs` and `wall_footprints`, confirming room tracing as a prerequisite.  
2. **Sequential Wall Construction:** `build_wall_footprints` → `extrude_walls` → `cut_openings` is required to create wall solids with openings.  
   - *Observation (R14, Steps 3–5):* `wall_footprints` (Step 3) → `wall_solids` (Step 4) → `walls_with_openings` (Step 5) follows this sequence.  
3. **Final Publication Depends on All Artifacts:** `publish` requires `floor_slabs`, `walls_with_openings`, and `metric_mosaic` (from starting stock).  
   - *Observation (R14, Step 6):* `publish` succeeds only after all components are available.  

**Unresolved Cases:**  
- **Alternative Order for Floor Slabs:** Could `build_floor_slabs` be delayed until after walls? The evidence does not rule this out, as the trajectory assumes `floor_slabs` is built early.  
- **Dependency on `metric_mosaic`:** The starting stock includes `metric_mosaic`, but its role in the workflow is untested. It may or may not be critical for subsequent steps.  

**Caveats:**  
- This trajectory does not validate parallelism or reordering of independent steps (e.g., `split_intersections` or `calibrate_east_sheet`).  
- The success of `publish` does not confirm that all steps are strictly necessary; missing steps could still yield an incomplete model.  

**Applicability:**  
Use this workflow when starting stock includes `assembled_plan`, `door_positions`, `metric_mosaic`, `split_axes`, `wall_axes`, and `wall_network`. Avoid if any of these are absent or if alternative calibration steps (e.g., `calibrate_east_sheet`) are required.
