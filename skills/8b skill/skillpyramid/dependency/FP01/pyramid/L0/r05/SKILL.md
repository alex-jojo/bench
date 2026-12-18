---
name: dependency-fp01-r05
description: |
  Provisional Skill: Wall Openings Workflow
---

### Provisional Skill: Wall Openings Workflow  
**Supported Rule**: To produce `walls_with_openings`, the sequence **extrude_walls → resolve_door_positions → cut_openings** is required.  
**Applicability**: This order ensures wall solids exist before determining openings and that door positions are resolved relative to the extruded walls.  
**Observations**:  
- Trajectory R05 successfully completes the task by following this sequence, producing `walls_with_openings` (Step 4).  
- `cut_openings` depends on `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`).  
- The trajectory rules out alternative orders (e.g., resolving door positions before extruding walls) as they would leave dependencies unmet.  

**Unresolved Cases**:  
- If `door_positions` were pre-existing, could `resolve_door_positions` be skipped? The evidence does not address this.  
- Could `cut_openings` operate on non-extruded walls? The successful trajectory and tool dependencies rule this out.  

**Citation**: Trajectory R05 (Steps 2–4) validates the sequence as necessary for the deliverable.
