---
name: dependency-fp01-r14
description: |
  Provisional Skill: Wall Opening Fabrication Workflow
---

### Provisional Skill: Wall Opening Fabrication Workflow

**Supported Rule**:  
To deliver `walls_with_openings`, process the wall axes → split intersections → weld endpoints → build wall footprints → extrude walls → resolve door positions → cut openings. This sequence is valid when starting with `assembled_plan`, `east_metric`, and `west_metric` (as in trajectory R14).

**Applicability**:  
- **Required Input**: `assembled_plan` (already present in starting_stock).  
- **Intermediate Outputs**: `wall_axes`, `split_axes`, `wall_network`, `wall_solids`, `door_positions` must be generated in order.  
- **Final Output**: `walls_with_openings` is produced by `cut_openings` after resolving door positions.  

**Observations from R14**:  
- All steps completed successfully with no irreversible failures.  
- `cut_openings` was the last processing step before `publish`, confirming it satisfies the deliverable.  

**Untested Possibilities**:  
- Alternative ordering of `split_intersections` and `weld_endpoints` (not ruled out by this trajectory).  
- Whether `resolve_door_positions` could be deferred until after `extrude_walls` (not tested here).  

**Limitations**:  
- A single trajectory cannot confirm this is the *only* valid sequence.  
- No evidence yet about handling missing inputs (e.g., if `assembled_plan` were absent).  

**Cited Evidence**:  
- Trajectory R14 steps 1–7 (actions: `extract_wall_axes`, `split_intersections`, `weld_endpoints`, `build_wall_footprints`, `extrude_walls`, `resolve_door_positions`, `cut_openings`).  
- Final `publish` confirmed `walls_with_openings` was in inventory.
