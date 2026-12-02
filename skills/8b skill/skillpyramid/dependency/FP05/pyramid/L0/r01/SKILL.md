---
name: dependency-fp05-r01
description: |
  Skill: Resolving Door Positions Requires Wall Network Formation
---

### Skill: Resolving Door Positions Requires Wall Network Formation  
**Supported Rule**: In this instance, `resolve_door_positions` can only be executed after `weld_endpoints` completes, as evidenced by the trajectory where `door_positions` was produced only after `wall_network` existed.  
**Applicability**: This rule applies when the target output is `door_positions` and the inventory includes `wall_network`.  
**Unresolved Cases**:  
- **Alternative Path**: Could `resolve_door_positions` work without `wall_network` in other configurations? The evidence here rules out this possibility for this instance.  
- **Dependency Scope**: The sequence `calibrate_west_sheet → stitch_sheets → extract_wall_axes → split_intersections → weld_endpoints → resolve_door_positions` is critical, but other workflows (e.g., using `extrude_walls` or `cut_openings`) might introduce divergent dependencies.  
**Citation**: Trajectory `R01` (steps 1–7) confirms `door_positions` was generated after `wall_network` (step 5).
