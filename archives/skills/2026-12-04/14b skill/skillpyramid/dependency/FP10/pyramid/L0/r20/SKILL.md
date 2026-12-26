---
name: dependency-fp10-r20
description: |
  Provisional Skill: Floor-Plan Model Assembly
---

### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules**  
In this instance, the required deliverable (`complete_model`) depends on:  
1. **`build_floor_slabs`** to generate room floor slabs (observed in trajectory R20, step 1).  
2. **`build_wall_footprints`** to construct wall footprints (trajectory R20, step 2).  
3. **`extrude_walls`** to create full-height wall solids (trajectory R20, step 3).  
4. **`cut_openings`** to finalize wall solids with scheduled door openings (trajectory R20, step 4).  

**Applicability**  
These steps were necessary because the starting inventory lacked `floor_slabs` and `walls_with_openings`, which are critical for the `complete_model`. The existing inventory included preprocessed elements like `assembled_plan`, `wall_network`, and `door_positions`, allowing reuse of these artifacts without recalibrating fragments or re-extracting axes.  

**Untested Possibilities vs. Ruled-Out Cases**  
- **Untested**: Calibration of fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) or re-splitting axes (`split_intersections`) was not required here, as `assembled_plan` and `split_axes` were already present. However, these steps might be necessary in cases where fragment alignment or axis integrity is unverified.  
- **Ruled Out**: Repeating prior operations (e.g., re-running `trace_rooms` or `weld_endpoints`) was unnecessary, as the starting inventory already included `room_boundaries` and `wall_network`. Repeating these would void the candidate.  

**Unresolved Cases**  
This trajectory does not confirm whether `metric_mosaic` or `east_metric`/`west_metric` are strictly required for publication, as they were present in the starting stock but unused. Alternative paths involving calibration or reassembly remain plausible in other contexts.  

**Cited Trajectory**  
- R20: Steps 1–4 confirm the sequence `build_floor_slabs` → `build_wall_footprints` → `extrude_walls` → `cut_openings` as valid for completing the model.
