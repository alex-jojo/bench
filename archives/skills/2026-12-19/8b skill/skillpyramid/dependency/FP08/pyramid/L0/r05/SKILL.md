---
name: dependency-fp08-r05
description: |
  Provisional Skill: Sequential Processing for Wall Openings
---

### Provisional Skill: Sequential Processing for Wall Openings  
**Supported Rules**:  
1. **Dependent Processing Order**: To produce `walls_with_openings`, the following steps must be executed in sequence:  
   - `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `trace_rooms` → `resolve_door_positions` → `cut_openings`.  
   This order ensures all prerequisites (e.g., wall network, door positions) are available for `cut_openings`.  

2. **Inventory Completeness**: The `publish` tool requires `walls_with_openings` and all intermediate outputs (`assembled_plan`, `metric_mosaic`, etc.) from the starting stock. Missing steps (e.g., skipping `trace_rooms`) would void the candidate.  

**Unresolved Cases**:  
- **Alternative Paths**: Could `resolve_door_positions` be omitted if door placements are inferred from `wall_solids`? The trajectory rules this out, as `door_positions` is explicitly needed for `cut_openings`.  
- **Tool Redundancy**: Is `split_intersections` always required? The trajectory’s success depends on it, but other workflows might bypass it if axes are pre-split.  

**Observations**:  
- Trajectory R05’s success validates the sequence but does not generalize to all cases (e.g., workflows with pre-split axes).  
- `cut_openings` is the terminal step for the target output, confirming its position in the skill’s dependency chain.  

**Caveat**: This skill applies to the instance’s specific conditions; variations in starting stock or tool availability may require adjustments.
