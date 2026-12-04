---
name: dependency-fp08-r05
description: |
  Provisional Skill: **Construct Wall Openings in a Floor Plan**
---

### Provisional Skill: **Construct Wall Openings in a Floor Plan**

**Supported Rules**  
1. **Dependency Chain for Wall Openings**:  
   To produce `walls_with_openings`, the following sequence is required:  
   - `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `trace_rooms` → `resolve_door_positions` → `cut_openings`.  
   This ensures wall geometry is fully defined (`wall_solids`) and openings are positioned (`door_positions`) before cutting.  

2. **Inventory Validation**:  
   - `publish` can only be used when `walls_with_openings` is confirmed in `available_outputs`.  
   - Intermediate outputs like `wall_network` and `room_boundaries` are prerequisites for resolving door positions.  

**Applicability**  
- This sequence applies when the starting inventory includes `assembled_plan`, `wall_axes`, and `metric_mosaic` (as in this instance).  
- Reordering steps like `trace_rooms` or `resolve_door_positions` may be possible if dependencies are met, but this trajectory confirms the observed order.  

**Unresolved Cases**  
- **Untested Possibility**: Could `split_intersections` and `weld_endpoints` be skipped if `wall_network` is already present?  
- **Evidence Rules Out**: Skipping `extrude_walls` or `resolve_door_positions` would prevent `walls_with_openings` from being generated.  

**Trajectory Reference**  
- **ID**: R05  
- **Observations**: All steps in the chain were executed sequentially, with `cut_openings` producing `walls_with_openings` as the final output.  

**Alternative Explanations**  
- If `door_positions` are precomputed, `resolve_door_positions` might be redundant. However, this instance required it, suggesting it is a standard dependency.
