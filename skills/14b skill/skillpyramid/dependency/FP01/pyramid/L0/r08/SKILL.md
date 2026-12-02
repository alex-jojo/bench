---
name: dependency-fp01-r08
description: |
  Provisional Skill: **Wall Processing Required for Complete Model**
---

### Provisional Skill: **Wall Processing Required for Complete Model**

**Observations from Trajectory R08:**  
- The trajectory successfully completed steps to assemble the plan (`stitch_sheets`), extract and process wall axes (`extract_wall_axes`, `split_intersections`, `weld_endpoints`), resolve door positions (`resolve_door_positions`), trace rooms (`trace_rooms`), and build floor slabs (`build_floor_slabs`).  
- However, the `publish` step failed with a `publication_rejected` status, indicating the required `complete_model` was not fully realized.  

**Supported Rules:**  
1. **Floor slabs alone are insufficient** for the `complete_model` deliverable. The inventory after step 7 included `floor_slabs`, but the submission failed, implying additional wall-related artifacts (e.g., `walls_with_openings`) were missing.  
2. **Wall processing steps** (`extrude_walls`, `cut_openings`) were not executed in this trajectory. These steps are logically required to generate `walls_with_openings`, which likely constitute the "walls with scheduled door openings" specified in the task target.  

**Untested Possibility vs. Evidence-Ruled-Out Cases:**  
- **Untested:** Whether `extrude_walls` and `cut_openings` could be reordered or omitted if door positions are already resolved.  
- **Ruled Out:** The assumption that `floor_slabs` alone satisfy the `complete_model` requirement. The failure to publish after building floors confirms this.  

**Applicability:**  
This skill applies to tasks requiring both floor and wall elements. Future trajectories must ensure wall solids are extruded, openings are cut, and these outputs are included in the inventory before submission.  

**Cited Trajectory:**  
- R08: Failed submission after `build_floor_slabs` but missing `walls_with_openings`.
