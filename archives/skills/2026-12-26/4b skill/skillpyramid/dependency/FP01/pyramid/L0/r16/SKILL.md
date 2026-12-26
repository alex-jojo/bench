---
name: dependency-fp01-r16
description: |
  **Skill:**
---

**Skill:**  
The `resolve_door_positions` tool is applicable when wall axes (`wall_axes`) and a wall network (`wall_network`) are available, as demonstrated by the trajectory. The sequence of `split_intersections` (producing `split_axes`) and `weld_endpoints` (producing `wall_network`) prepares the inputs required for `resolve_door_positions` to generate `door_positions`.  

**Observations:**  
- The trajectory confirms that `resolve_door_positions` successfully produces `door_positions` after `split_intersections` and `weld_endpoints` are completed.  
- The final `publish` action succeeds, validating that `door_positions` meets the required output.  

**Untested Possibility:**  
Could `resolve_door_positions` operate without prior `split_intersections` or `weld_endpoints`? The trajectory does not test this, as the steps were executed in the specified order.  

**Evidence-Ruled-Out Cases:**  
- No other tool produces `door_positions` (only `resolve_door_positions` in the provided tools).  
- `split_intersections` and `weld_endpoints` are not redundant, as their outputs (`split_axes`, `wall_network`) are explicitly required for `resolve_door_positions` to function.  

**Alternative Explanations:**  
- `door_positions` might depend on `assembled_plan` or `east_metric/west_metric`, but the trajectory shows `resolve_door_positions` succeeds independently of these.  
- The success of `publish` could rely on other outputs (e.g., `assembled_plan`), but the critical step remains `resolve_door_positions`.  

**Applicability:**  
This skill applies to work orders requiring door positions in model coordinates, provided wall axes and network are preprocessed.
