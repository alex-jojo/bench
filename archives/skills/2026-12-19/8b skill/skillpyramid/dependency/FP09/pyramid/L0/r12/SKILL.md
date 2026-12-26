---
name: dependency-fp09-r12
description: |
  Skill: Resolving Door Positions Requires a Wall Network
---

### Skill: Resolving Door Positions Requires a Wall Network  
**Supported Rule**:  
To produce `door_positions`, the `wall_network` must be present in the inventory. This is achieved by first extracting wall axes (`extract_wall_axes`), splitting intersections (`split_intersections`), and welding endpoints (`weld_endpoints`).  

**Applicability**:  
This sequence is valid in the context of trajectory `R12`, where these steps were executed in order to satisfy the `resolve_door_positions` tool's prerequisite. The success of the task confirms that the wall network is necessary for locating door positions in model coordinates.  

**Unresolved Cases**:  
- **Alternative Path**: Could `resolve_door_positions` operate without a wall network (e.g., using `assembled_plan` directly)? The evidence from `R12` does not test this possibility, as the workflow explicitly relies on the wall network.  
- **Tool Dependencies**: The requirement for `wall_network` may depend on specific calibration steps (e.g., `calibrate_east_sheet`/`calibrate_west_sheet`), which are not explored in this trajectory.  

**Caveat**:  
This rule is provisional and derived from a single successful instance. It does not preclude other workflows or edge cases not tested here.
