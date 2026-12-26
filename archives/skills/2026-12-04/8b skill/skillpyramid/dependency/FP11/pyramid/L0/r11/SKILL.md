---
name: dependency-fp11-r11
description: |
  Provisional Skill: Resolving Door Positions is Critical for Floor Slab Construction
---

### Provisional Skill: Resolving Door Positions is Critical for Floor Slab Construction

**Supported Rules:**  
1. **Dependency Chain:** Resolving door positions (`resolve_door_positions`) is a prerequisite for constructing floor slabs (`build_floor_slabs`). This is inferred from the trajectory's failure at step 5, where the candidate was voided, preventing the completion of the task. Without resolved door positions, the workflow cannot proceed to generate floor slabs.  
2. **Tool Reuse:** The `wall_network` (produced by `weld_endpoints`) is a required input for `resolve_door_positions`, as evidenced by the available outputs after step 4. However, the failure suggests that additional dependencies (e.g., `door_positions` or `walls_with_openings`) might be missing, or the tool requires further calibration (e.g., `metric_mosaic` or `assembled_plan`).  

**Unresolved Cases:**  
- **Alternative Input Requirements:** The failure of `resolve_door_positions` could stem from untested dependencies, such as the absence of `walls_with_openings` (produced by `cut_openings`) or calibration of the assembled plan (`metric_mosaic`). The trajectory does not include these steps, leaving ambiguity about whether they are mandatory.  
- **Tool Failure Conditions:** The irreversible failure at step 5 does not specify whether the issue is due to missing inputs, invalid parameters, or an untested tool limitation. This rules out a general "always" rule but preserves the possibility of tool-specific constraints.  

**Observations:**  
- Trajectory **R11** successfully completes steps 1–4 (stitching sheets, extracting axes, splitting intersections, welding endpoints) but fails at step 5.  
- The required output `floor_slabs` is never produced, as the workflow terminates prematurely.  
- The failure of `resolve_door_positions` directly correlates with the inability to meet the task's objective, establishing its critical role.  

**Caveats:**  
- A single failure does not confirm that `resolve_door_positions` is universally required. Other trajectories might bypass this step if alternative workflows (e.g., direct slab construction without door alignment) are valid.  
- The absence of `cut_openings` or `calibrate_mosaic` in the trajectory leaves open whether these tools are optional or mandatory for the task.
