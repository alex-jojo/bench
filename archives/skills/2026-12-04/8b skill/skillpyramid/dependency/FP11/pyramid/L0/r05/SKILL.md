---
name: dependency-fp11-r05
description: |
  Skill: Constructing Walls with Openings
---

### Skill: Constructing Walls with Openings  
**Supported Rule**: To produce `walls_with_openings`, the sequence `build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings` is required. This sequence ensures wall solids are generated from footprints, door positions are resolved relative to walls, and openings are cut accordingly.  

**Applicability**:  
- **Confirmed**: The trajectory `R05` validates this sequence, as each step’s output (e.g., `wall_solids`, `door_positions`) is explicitly used in subsequent steps.  
- **Untested Possibility**: Could `resolve_door_positions` be bypassed if door placements are pre-defined? The evidence does not rule this out, as the trajectory assumes door positions are derived from wall networks or other data.  

**Observations**:  
- The starting stock included `wall_network`, but `split_intersections` and `weld_endpoints` were not used, suggesting these steps are optional if prerequisites are already met.  
- `cut_openings` depends on both `wall_solids` and `door_positions`, confirming the necessity of prior steps.  

**Unresolved Cases**:  
- Alternative workflows might exist if door positions are determined without resolving them (e.g., via direct coordinate input).  
- The role of `assembled_plan` and `room_boundaries` in this sequence remains unexplored, though they were present in the starting stock.  

**Citation**: Trajectory `R05` (steps 1–4) demonstrates the validated sequence, while the absence of failures in this case does not establish an "always" rule.
