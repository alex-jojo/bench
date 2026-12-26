---
name: dependency-fp11-r07
description: |
  Provisional Skill: Room Floor Slab Delivery Workflow
---

### Provisional Skill: Room Floor Slab Delivery Workflow

**Established Rules:**  
- To generate `floor_slabs`, **`room_boundaries`** must first be derived via **`trace_rooms`** (observed in trajectory R07: publication failed due to missing `floor_slabs`, which depends on unexecuted `trace_rooms`).  
- **`stitch_sheets`** and **`extract_wall_axes`** alone are insufficient for publication (trajectory R07: `publish` rejected after these steps).  

**Untested Possibilities:**  
- Whether **`build_wall_footprints`** or **`extrude_walls`** are required prerequisites for `trace_rooms` (not addressed in R07).  

**Evidence-Ruled-Out Cases:**  
- The assumption that **`assembled_plan`** + **`wall_axes`** alone suffice for `floor_slabs` (trajectory R07 explicitly failed publication without `room_boundaries`).  

**Alternative Explanations Preserved:**  
- The necessity of **`calibrate_mosaic`** (metric calibration of assembled plan) might still be untested, though not required in R07’s partial workflow.  

**Trajectory Reference:**  
- R07: `publish` failed at step 4 with available outputs `[assembled_plan, wall_axes]` but missing `room_boundaries` and `floor_slabs`.
