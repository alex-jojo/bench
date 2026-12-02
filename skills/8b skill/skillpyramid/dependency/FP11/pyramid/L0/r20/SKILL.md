---
name: dependency-fp11-r20
description: |
  Provisional Skill: **Floor Slabs Require Room Boundaries**
---

### Provisional Skill: **Floor Slabs Require Room Boundaries**

**Supported Rules:**  
To produce `floor_slabs`, the intermediate output `room_boundaries` must first be generated via `trace_rooms`. This step is necessary in this instance because the starting stock lacked `room_boundaries`, and the trajectory explicitly uses `trace_rooms` before `build_floor_slabs`.  

**Applicability:**  
This rule applies when the starting inventory does not include `room_boundaries` and the target output `floor_slabs` depends on room enclosures. The sequence `split_intersections → weld_endpoints → trace_rooms → build_floor_slabs` is validated here.  

**Unresolved Cases:**  
- **Alternative Path:** If `room_boundaries` were already present in the starting stock (e.g., from prior operations like `extract_wall_axes`), `trace_rooms` might be unnecessary. This scenario is untested in the provided trajectory.  
- **Excluded Possibility:** The evidence rules out using `wall_network` or `wall_solids` alone to derive `room_boundaries` for `floor_slabs` in this case.  

**Citation:**  
Trajectory `R20` (FP11) demonstrates that `trace_rooms` is critical here, as `room_boundaries` were not in the starting stock. The successful delivery of `floor_slabs` depends on this step.  

**Note:** This skill is context-specific and does not establish a universal rule. Other workflows might bypass `trace_rooms` if `room_boundaries` are pre-existing.
