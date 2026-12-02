---
name: dependency-fp01-r01
description: |
  **Skill:** Resolving door positions requires the wall network and assembled plan to map openings to model coordinates.
---

**Skill:** Resolving door positions requires the wall network and assembled plan to map openings to model coordinates.  

**Supported Rules:**  
- **Wall network availability:** The `weld_endpoints` tool produces `wall_network`, which is a prerequisite for `resolve_door_positions` (step 6).  
- **Assembled plan integration:** The `stitch_sheets` output (`assembled_plan`) is available in the inventory when `resolve_door_positions` is executed (step 6).  
- **Required output validation:** The `resolve_door_positions` tool directly produces `door_positions`, which is the target output for the work order (step 6).  

**Unresolved Cases:**  
- **Alternative pathways:** The trajectory does not test whether `resolve_door_positions` could bypass `wall_network` (e.g., using `wall_axes` or `split_axes` directly).  
- **Resource constraints:** The work order has 12 work units, but the trajectory uses 6 (step 6), leaving 6 unused—no evidence rules out alternative resource allocations.  

**Evidence Cited:**  
- Trajectory ID: `R01` (steps 1–7).  
- Key observations: `wall_network` and `assembled_plan` are in `available_outputs` when `resolve_door_positions` is called (step 6).  
- Final outcome: `door_positions` is published, confirming success.  

**Alternative Explanation:**  
The `resolve_door_positions` tool might rely on `wall_solids` or `wall_footprints` instead of `wall_network`, but the trajectory explicitly uses `weld_endpoints` to generate `wall_network` before calling `resolve_door_positions`, making this pathway the validated sequence.
