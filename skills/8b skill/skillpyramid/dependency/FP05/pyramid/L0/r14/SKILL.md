---
name: dependency-fp05-r14
description: |
  Provisional Skill: Wall Openings Workflow
---

### Provisional Skill: Wall Openings Workflow  
**Supported Rules:**  
1. **Sequence Dependency:** To produce `walls_with_openings`, the following steps must be executed in order:  
   - `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`.  
   - This sequence ensures wall solids (`wall_solids`) are properly formed, door positions are resolved, and openings are cut.  
2. **Intermediate Outputs:** The starting stock (`assembled_plan`, `wall_axes`, `east_metric`, `west_metric`) is sufficient to initiate the workflow, as no additional calibration (e.g., `calibrate_mosaic`) is required in this instance.  

**Unresolved Cases:**  
- **Alternative Orderings:** The evidence does not rule out whether `resolve_door_positions` could precede `extrude_walls` in other configurations.  
- **Tool Redundancy:** The role of `split_intersections` and `weld_endpoints` in forming `wall_network` is critical here, but their necessity might vary depending on preexisting wall geometry.  

**Observations:**  
- Trajectory `R14` successfully achieves `walls_with_openings` by strictly following the above sequence, confirming its validity for this instance.  
- No irreversible failures occurred, and all steps reused available outputs without duplication.  

**Caveat:** This skill applies to cases where wall footprints and door positions are explicitly required. Variations in input data (e.g., pre-existing wall solids) might alter the required steps.
