---
name: dependency-fp07-r05
description: |
  Provisional Skill: **Extrude walls before cutting openings**
---

### Provisional Skill: **Extrude walls before cutting openings**

**Supported Rules:**  
- To produce `walls_with_openings`, the required sequence is:  
  `wall_network` → `extrude_walls` (produces `wall_solids`) → `cut_openings` (produces `walls_with_openings`).  
- The failure at **step 7** (calling `trace_rooms` after `wall_network`) confirms that tracing rooms is not required for this deliverable and may interfere with subsequent steps.  

**Applicability:**  
- Observed in **trajectory R05**: After building `wall_network` (step 6), the next valid step is `extrude_walls`, not `trace_rooms`.  
- `cut_openings` depends on `wall_solids`, which requires `extrude_walls` to run first.  

**Unresolved Cases:**  
- Whether `trace_rooms` is ever valid for this instance (e.g., if room boundaries are needed for opening placement).  
- Alternative paths using `build_wall_footprints` or `build_floor_slabs` (not tested here).  

**Evidence:**  
- Trajectory R05 failed at step 7 when calling `trace_rooms` after `wall_network`, indicating this step is invalid for the target `walls_with_openings`.  
- No prior use of `extrude_walls` or `cut_openings` in the trajectory, implying they are missing steps.
