---
name: dependency-fp05-r14
description: |
  Provisional Skill: Wall Openings Workflow with Reused Wall Network Construction
---

### Provisional Skill: Wall Openings Workflow  
**Supported Rules**:  
1. **Sequential Dependency**: To produce `walls_with_openings`, the following steps must be executed in order:  
   - [reuse skill: construct-wall-network | when: wall_network is needed | provides: wall_network]  
   - `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`.  
   - This sequence ensures wall geometry is resolved through reused network construction, footprints are built, walls are extruded into solids, door positions are resolved, and openings are cut.  

2. **Publication Trigger**: Once `walls_with_openings` is generated, `publish` must be called immediately to finalize the deliverable.  

**Applicability**:  
- Valid for work orders requiring walls with openings, provided starting_stock includes `assembled_plan`, `wall_axes`, and calibration metrics (`east_metric`, `west_metric`).  
- Assumes no missing intermediate outputs (e.g., `split_axes`, `wall_network`, `door_positions`).  

**Unresolved Cases**:  
- **Alternative Order**: Could `resolve_door_positions` precede `extrude_walls`? The evidence does not test this, but the observed success rules out failure in this specific context.  
- **Missing Inputs**: If `wall_footprints` or `wall_solids` were absent, `cut_openings` would fail. This case avoids such scenarios.  

**Citation**: Trajectory `R14` (FP05) demonstrates this workflow achieving `task_success` with a process_score of 1.0.
