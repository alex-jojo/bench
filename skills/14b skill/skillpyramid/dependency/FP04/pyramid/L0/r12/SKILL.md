---
name: dependency-fp04-r12
description: |
  Provisional Skill: Floor-Plan Model Assembly Sequence
---

### Provisional Skill: Floor-Plan Model Assembly Sequence

**Supported Rule:**  
In this instance, the successful completion of the floor-plan model required the sequential execution of **`build_wall_footprints` → `extrude_walls` → `trace_rooms` → `build_floor_slabs` → `resolve_door_positions` → `cut_openings`** followed by `publish`. This sequence ensured the availability of intermediate outputs (e.g., `wall_solids`, `door_positions`) necessary for final publication of `complete_model`.

**Applicability:**  
- **Confirmed Dependencies:**  
  - `build_wall_footprints` and `extrude_walls` generate `wall_solids`, required for `cut_openings`.  
  - `resolve_door_positions` provides `door_positions`, a prerequisite for `cut_openings`.  
  - `trace_rooms` and `build_floor_slabs` produce `room_boundaries` and `floor_slabs`, which are part of the `complete_model` deliverable.  
- **Starting Stock Utilization:**  
  The initial inventory included `assembled_plan`, `split_axes`, and `wall_network`, bypassing earlier calibration or stitching steps (e.g., `stitch_sheets`, `calibrate_east_sheet`).  

**Unresolved Cases:**  
- **Untested Alternatives:**  
  The trajectory does not rule out reordering independent operations (e.g., `inspect` earlier or `weld_endpoints` before `extrude_walls`).  
- **Missing Generalization:**  
  This sequence assumes `wall_network` and `split_axes` are preprocessed. If these were absent, calibration or axis-splitting steps might be required.  

**Evidence from Trajectory R12:**  
- Observations confirm that all required outputs (`floor_slabs`, `walls_with_openings`) were generated before `publish`.  
- Repeating steps (e.g., recalibrating sheets) was unnecessary, as `metric_mosaic` and `assembled_plan` were already in `starting_stock`.  

**Limitation:**  
A single trajectory cannot establish universal dependencies. For example, `calibrate_mosaic` was unused here but might be required if `metric_mosaic` were missing.
