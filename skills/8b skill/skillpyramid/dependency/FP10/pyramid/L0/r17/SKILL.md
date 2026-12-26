---
name: dependency-fp10-r17
description: |
  Provisional Skill: **Wall Openings Require Explicit Cutting**
---

### Provisional Skill: **Wall Openings Require Explicit Cutting**  
**Supported Rules:**  
1. **Sequence Dependency:** `resolve_door_positions` must precede `cut_openings` to ensure door openings are scheduled before cutting.  
2. **Completeness Requirement:** `walls_with_openings` (produced by `cut_openings`) is a mandatory artifact for `publish` to succeed.  
3. **Single-Use Constraint:** Repeating `cut_openings` or using incomplete inputs (e.g., missing `wall_solids`) voids the candidate.  

**Observations from Trajectory R17:**  
- The trajectory successfully executed steps up to `extrude_walls`, producing `wall_solids`, but omitted `cut_openings`.  
- The final `publish` failed, indicating `walls_with_openings` was absent.  
- `resolve_door_positions` (step 3) produced `door_positions`, but no subsequent step applied these to cut openings.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `resolve_door_positions` implicitly create `walls_with_openings`? The evidence rules this out, as `door_positions` alone does not satisfy the required output.  
- **Alternative Explanation:** Perhaps `metric_mosaic` or `assembled_plan` could substitute for `walls_with_openings`, but the rejection of `publish` suggests this is not valid.  

**Applicability:**  
This skill applies to workflows requiring door openings in walls. The trajectory demonstrates that omitting `cut_openings` leads to incomplete models, but the necessity of this step remains untested in other contexts.
