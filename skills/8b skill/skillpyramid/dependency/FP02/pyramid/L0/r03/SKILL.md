---
name: dependency-fp02-r03
description: |
  Provisional Skill: Wall Openings Require Prior Door Positioning and Cutting
---

### Provisional Skill: Wall Openings Require Prior Door Positioning and Cutting

**Supported Rules:**  
1. **Cut Openings Dependency:** The output `walls_with_openings` requires prior execution of `resolve_door_positions` to determine opening locations.  
2. **Missing Critical Step:** The trajectory failed because `cut_openings` was omitted, even though `door_positions` (produced in step 4) was available.  
3. **Publication Condition:** The `publish` tool can only succeed if `walls_with_openings` is in the inventory.  

**Applicability:**  
- This rule applies when the target deliverable explicitly requires `walls_with_openings`.  
- It is valid for work orders where `resolve_door_positions` and `cut_openings` are distinct steps.  

**Unresolved Cases:**  
- **Alternative Path:** Could `walls_with_openings` be generated without `resolve_door_positions` (e.g., via direct geometric inference)? The evidence does not rule this out, as the trajectory did not test this possibility.  
- **Order of Operations:** While `cut_openings` is missing, the sequence of other steps (e.g., `trace_rooms`, `build_floor_slabs`) may or may not be relevant to the target.  

**Citations:**  
- Trajectory `R03` shows `door_positions` was produced (step 4) but `cut_openings` was never executed.  
- The final `publish` step failed due to absence of `walls_with_openings` (observed in step 7).  

**Note:** A single trajectory cannot confirm that `cut_openings` is always required. However, the absence of this step in a trajectory where `door_positions` exists strongly suggests it is a necessary precursor.
