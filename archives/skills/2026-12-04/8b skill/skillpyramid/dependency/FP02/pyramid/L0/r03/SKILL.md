---
name: dependency-fp02-r03
description: |
  Skill: **Mandatory Step for Walls with Openings**
---

### Skill: **Mandatory Step for Walls with Openings**  
**Supported Rule**: To produce `walls_with_openings`, the tool `cut_openings` must be executed **after** `resolve_door_positions` and **before** `publish`.  
**Applicability**: This rule applies when the target deliverable explicitly requires scheduled openings in walls (e.g., door/ window placements).  
**Unresolved Case**: If `cut_openings` is omitted, publication fails even if all other steps (e.g., `resolve_door_positions`, `weld_endpoints`) are completed.  
**Evidence**:  
- Trajectory R03 failed publication because `walls_with_openings` was never generated.  
- `cut_openings` was not invoked in the steps, despite `door_positions` (required for openings) being available.  
- `walls_with_openings` is a prerequisite for `publish` (per the work order’s `required_output`).  
**Alternative Explanation**: The absence of `cut_openings` could be due to a missing tool dependency or an untested workflow, but the evidence rules out other steps compensating for this omission.  
**Citation**: Trajectory ID `R03`, observation at step 7 (publication rejection).
