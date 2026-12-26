---
name: dependency-fp01-r18
description: |
  Provisional Skill: Wall Openings Workflow
---

### Provisional Skill: Wall Openings Workflow  
**Supported Rules:**  
1. **Sequence Dependency:** To achieve `walls_with_openings`, the following steps must be executed in order:  
   - `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`.  
   - This sequence ensures wall solids (`wall_solids`) are prepared with resolved door positions (`door_positions`) before cutting openings.  

2. **Intermediate Outputs Required:**  
   - `split_axes` (from `split_intersections`) and `wall_network` (from `weld_endpoints`) are prerequisites for `build_wall_footprints`.  
   - `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`) are mandatory inputs for `cut_openings`.  

**Applicability:**  
Valid for trajectories where starting_stock includes `assembled_plan`, `wall_axes`, and calibration outputs (`east_metric`, `west_metric`).  

**Unresolved Cases:**  
- **Alternative Path:** Could `resolve_door_positions` be executed before `extrude_walls`? The evidence does not test this permutation.  
- **Missing Inputs:** If `wall_solids` were absent, `cut_openings` would fail, but this scenario is not observed in the trajectory.  

**Citation:**  
Trajectory R18 (FP01) confirms this workflow succeeds with the given starting_stock. No irreversible failures occurred, and the final `walls_with_openings` was accepted via `publish`.  

**Note:** This skill is provisional; other sequences or starting conditions may yield different outcomes.
