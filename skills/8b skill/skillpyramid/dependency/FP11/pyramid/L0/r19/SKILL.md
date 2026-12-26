---
name: dependency-fp11-r19
description: |
  Provisional Skill: **Door Openings Require Resolving Positions and Cutting Walls**
---

### Provisional Skill: **Door Openings Require Resolving Positions and Cutting Walls**

**Supported Rules:**  
1. **Resolution of door positions** (`resolve_door_positions`) and **cutting openings** (`cut_openings`) are prerequisites for generating `walls_with_openings`, a required component of the `complete_model`.  
2. **Tracing rooms** (`trace_rooms`) and **welding endpoints** (`weld_endpoints`) must occur before resolving door positions, as `room_boundaries` and `wall_network` are dependencies for locating openings.  

**Applicability:**  
This rule applies when the trajectory includes `trace_rooms` and `weld_endpoints` but lacks `resolve_door_positions` and `cut_openings` prior to publication. The sequence `trace_rooms → resolve_door_positions → cut_openings → publish` is necessary to satisfy the `complete_model` requirement.  

**Unresolved Cases:**  
- The trajectory in **R19** failed to include `resolve_door_positions` and `cut_openings`, leading to a rejected publication. This does **not** establish a universal rule (e.g., "always require these steps"), as other trajectories might succeed without them under different conditions (e.g., pre-existing `walls_with_openings`).  
- The absence of `door_positions` and `walls_with_openings` in the final inventory (step 7) confirms that these steps were **not executed**, but does not rule out alternative paths (e.g., using `metric_mosaic` or `calibrate_mosaic` to infer openings).  

**Citation:**  
Trajectory **R19** (instance FP11) demonstrates that omitting `resolve_door_positions` and `cut_openings` results in a rejected publication, while the presence of `room_boundaries` and `wall_network` suggests these steps are logically prior to door-opening operations.  

**Alternative Explanations:**  
- The `assembled_plan` might indirectly encode door positions, potentially bypassing `resolve_door_positions`.  
- If `walls_with_openings` were pre-existing in `starting_stock`, the steps could be skipped, but this is not the case here.  

**Conclusion:**  
The sequence `trace_rooms → resolve_door_positions → cut_openings` is critical for completing the model, but this rule is provisional and context-dependent.
