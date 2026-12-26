---
name: dependency-fp11-r08
description: |
  Skill: Avoid Unnecessary Wall Footprint Construction in Assembled Plans
---

### Skill: Avoid Unnecessary Wall Footprint Construction in Assembled Plans  
**Supported Rules:**  
1. **Extrude Walls Before Openings:** If an assembled plan (`assembled_plan`) and wall network (`wall_network`) are available, extrude walls to generate `wall_solids` before cutting openings. This bypasses the need for `build_wall_footprints` when wall footprints are already implied by the network.  
2. **Door Position Resolution Dependency:** Cutting openings (`cut_openings`) requires `door_positions`, which must be resolved after calibrating fragments and stitching sheets.  

**Applicability:**  
- **Valid in this instance (R08):** The trajectory failed due to an invalid attempt to use `build_wall_footprints` when `wall_network` (from `weld_endpoints`) already exists. This suggests wall footprints are redundant here.  
- **Untested in general:** The rule assumes `wall_network` suffices for extrusion; if wall footprints were explicitly required in other cases, this could fail.  

**Unresolved Cases:**  
- **Alternative Path:** If wall footprints were necessary for alignment in other instances, this rule would not apply. The evidence from R08 rules out `build_wall_footprints` for this specific workflow but does not generalize to all scenarios.  

**Observations:**  
- Step 7’s failure (`candidate_void`) directly links to the invalid use of `build_wall_footprints` when `wall_network` was already available.  
- The required output `walls_with_openings` depends on `cut_openings`, which requires `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`).  

**Conclusion:**  
In this instance, `build_wall_footprints` is unnecessary. The correct sequence is: `extrude_walls` → `resolve_door_positions` → `cut_openings`. This avoids the voided operation and aligns with the required output.
