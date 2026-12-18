---
name: dependency-fp03-r10
description: |
  Skill: Floor Slab Construction Dependency
---

### Skill: Floor Slab Construction Dependency  
**Supported Rule:** To generate `floor_slabs`, the workflow requires a valid `wall_network` and must execute `build_floor_slabs` after resolving door positions.  
**Applicability:** This rule applies when `wall_network` is confirmed and `door_positions` are resolved, as these are prerequisites for slab construction.  
**Unresolved Case:** The trajectory failed at `resolve_door_positions`, preventing further steps. This does not definitively rule out the possibility that `build_floor_slabs` could succeed in a scenario where door positions are resolved.  
**Observations:**  
- Trajectory R10’s failure to produce `floor_slabs` aligns with the absence of `build_floor_slabs` in the steps.  
- The `wall_network` was created (step 4), but without resolved door positions, the workflow terminated.  
**Alternative Explanation:** If `door_positions` were not required for slab construction, `build_floor_slabs` might still be applicable. However, the failure here rules out completing the task without resolving door positions.  
**Citation:** Trajectory R10 (step 5 failure), observations from steps 1–4.
