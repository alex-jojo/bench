---
name: dependency-fp09-r10
description: |
  Provisional Skill: Wall Openings Require Extrusion Before Cutting
---

### Provisional Skill: Wall Openings Require Extrusion Before Cutting  

**Supported Rules:**  
1. **Extrusion is prerequisite for openings:** To produce `walls_with_openings`, the wall solids (`wall_solids`) must first be generated via `extrude_walls`. This step is necessary because openings are cut into existing wall solids, not directly from footprints or networks.  
   - *Evidence:* The trajectory failed at `build_wall_footprints` (step 7), suggesting that wall footprints are not a direct path to openings. The missing `wall_solids` (required for `cut_openings`) indicates that extrusion was skipped.  

2. **Door positions must align with wall solids:** The `resolve_door_positions` tool depends on `wall_solids` to locate openings. Without extrusion, door positions cannot be resolved, blocking `cut_openings`.  
   - *Evidence:* The trajectory omitted `extrude_walls`, leaving no `wall_solids` for `resolve_door_positions` or `cut_openings`.  

**Unresolved Cases:**  
- **Alternative path via wall footprints:** The failed `build_wall_footprints` step might suggest a competing pathway, but the evidence rules this out. The tool’s failure (voided candidate) confirms that wall footprints are incompatible with the target output `walls_with_openings` in this context.  
- **Role of wall_network:** While `wall_network` was produced (step 6), it does not substitute for `wall_solids` in this workflow. The absence of `extrude_walls` highlights a dependency gap.  

**Applicability:**  
This skill applies when the target is `walls_with_openings` and the inventory includes `wall_network` but lacks `wall_solids`. It rules out using `build_wall_footprints` or skipping extrusion.  

**Citations:**  
- Trajectory `R10` (step 7): `build_wall_footprints` failed, voiding the candidate.  
- Missing `wall_solids` in available outputs (steps 1–6) confirms extrusion was unexecuted.
