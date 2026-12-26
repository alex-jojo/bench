---
name: dependency-fp07-r10
description: |
  Provisional Skill: Sequential Processing for Complete Model Assembly
---

### Provisional Skill: Sequential Processing for Complete Model Assembly

**Supported Rules:**  
1. **Extrude walls first** to generate `wall_solids` (required for `cut_openings`).  
2. **Trace rooms** to produce `room_boundaries` (necessary for `build_floor_slabs`).  
3. **Resolve door positions** before cutting openings to ensure accurate `walls_with_openings`.  
4. **Build floor slabs** after room boundaries are defined.  
5. **Publish** only when all artifacts (`floor_slabs`, `walls_with_openings`, `assembled_plan`, etc.) are available.  

**Applicability:**  
This sequence is valid for work orders requiring a `complete_model` deliverable, given starting stock including `assembled_plan`, `wall_network`, and metric calibrations.  

**Unresolved Cases:**  
- **Alternative order:** Could `split_intersections` or `weld_endpoints` be interleaved? The evidence does not test this.  
- **Dependency gaps:** If `wall_solids` were missing, `cut_openings` would fail, but this trajectory assumes prior steps are complete.  

**Cited Evidence:**  
Trajectory R10 (FP07) successfully completes the task by strictly following this order, with each step’s output directly enabling the next. The terminal `publish` accepts the deliverable, confirming the sequence’s validity for this instance.  

**Note:** This rule is provisional and applies only to the observed conditions. Other workflows may require adjustments.
