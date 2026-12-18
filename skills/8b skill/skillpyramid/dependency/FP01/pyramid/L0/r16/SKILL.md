---
name: dependency-fp01-r16
description: |
  Skill: **Door Position Resolution Depends on Wall Network Formation**
---

### Skill: **Door Position Resolution Depends on Wall Network Formation**

**Supported Rules:**  
In the context of resolving door positions (`resolve_door_positions`), the trajectory demonstrates that **splitting intersections** (`split_intersections`) and **welding endpoints** (`weld_endpoints`) must precede this step. These actions generate `split_axes` and `wall_network`, respectively, which are inferred as prerequisites for locating door positions in model coordinates. The successful completion of the work order (R16) confirms that this sequence is valid for the recorded conditions.

**Applicability:**  
This rule applies when the target deliverable is `door_positions` and the starting inventory includes `wall_axes` (from `split_intersections`) and other foundational outputs like `assembled_plan` or `wall_solids`. It is specific to the instance where `resolve_door_positions` was executed after `split_intersections` and `weld_endpoints`.

**Unresolved Cases:**  
- **Alternative Explanation:** The `resolve_door_positions` tool might not strictly require `wall_network` in all scenarios. This trajectory’s success does not rule out the possibility of resolving door positions independently in other contexts.  
- **Untested Possibility:** If `wall_network` is absent, could `resolve_door_positions` still succeed via alternative dependencies (e.g., `wall_axes` alone)? The evidence here does not address this, as the trajectory assumes `wall_network` was necessary.  

**Citation:**  
Trajectory R16 (FP01) shows `resolve_door_positions` was executed after `split_intersections` and `weld_endpoints`, producing `door_positions` as the final deliverable. This sequence is critical for the instance’s success.
