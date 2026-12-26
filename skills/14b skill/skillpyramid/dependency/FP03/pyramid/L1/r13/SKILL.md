---
name: dependency-fp03-r13
description: |
  Provisional Skill: **Wall Opening Delivery Workflow**
---

### Provisional Skill: **Wall Opening Delivery Workflow**

**Supported Rules:**  
- To deliver `walls_with_openings`, **extrude_walls** and **cut_openings** must be executed in sequence.  
- **Stitch_sheets** and **calibrate_*_sheet** operations alone are insufficient for publication, as observed in trajectory R13 (publication rejected despite assembled_plan, east_metric, and west_metric).  

**Applicability:**  
- This rule applies when the target is `walls_with_openings` and the starting_stock includes `source_sheets`.  
- Trajectory R13 confirms that missing **extrude_walls** and **cut_openings** voids the candidate for publication.  

**Unresolved Cases:**  
- Alternative dependencies (e.g., [reuse skill: trace-rooms-for-room-boundaries | when: wall_network available | provides: room_boundaries]) are not tested in this trajectory and cannot be ruled out.  
- The role of `resolve_door_positions` or `weld_endpoints` in enabling `cut_openings` remains unverified.  

**Observations from R13:**  
- After calibrating sheets and stitching, the inventory lacked `wall_solids` (required for `cut_openings`).  
- Publication failed because `walls_with_openings` was not in the confirmed inventory.  

**Evidence-Ruled-Out Possibility:**  
- Publishing without completing `extrude_walls` and `cut_openings` is invalid (trajectory R13 outcome).  

**Untested Possibility:**  
- Whether [reuse skill: trace-rooms-for-room-boundaries | when: wall_network available | provides: room_boundaries] or `build_wall_footprints` could generate intermediate outputs to enable `extrude_walls` (not addressed in R13).  

---  
This skill prioritizes completing the wall-solid pipeline (`extrude_walls` → `cut_openings`) for publication, while preserving alternative pathways not confirmed by this trajectory.
