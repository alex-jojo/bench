---
name: dependency-fp11-r16
description: |
  Skill: Wall Openings Workflow
---

### Skill: Wall Openings Workflow  
**Supported Rule**: To produce `walls_with_openings`, the sequence `build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings` is required. This is validated by trajectory **R16**, where these steps generated the required output without conflicts.  

**Observations**:  
- `build_wall_footprints` and `extrude_walls` create `wall_solids`, which are prerequisites for `cut_openings`.  
- `resolve_door_positions` provides the necessary coordinates for openings, ensuring `cut_openings` can execute.  
- The starting stock included `wall_network` and `wall_axes`, but the trajectory explicitly used `build_wall_footprints` and `extrude_walls`, indicating these steps are critical in this instance.  

**Untested Possibilities**:  
- Could `resolve_door_positions` be bypassed if door placements are pre-defined? The evidence does not rule this out, but the trajectory’s success relies on this step.  
- Could `walls_with_openings` be generated without `build_wall_footprints` if `wall_solids` exist? The starting stock lacked `wall_solids`, so this remains untested.  

**Reservations**:  
- The sequence assumes `wall_footprints` and `wall_solids` are necessary. Alternative workflows using `wall_network` or `assembled_plan` might exist but are not validated here.  
- The success of R16 does not confirm this sequence is universally applicable, as starting stock and task requirements vary.  

**Citation**: Trajectory R16’s successful completion confirms the sequence’s validity under its specific conditions.
