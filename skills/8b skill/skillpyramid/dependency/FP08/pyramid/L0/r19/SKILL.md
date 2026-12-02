---
name: dependency-fp08-r19
description: |
  Provisional Skill: Wall Openings Workflow
---

### Provisional Skill: Wall Openings Workflow  
**Supported Rule**: To deliver walls with scheduled openings, first extrude walls into solids (`extrude_walls`), then resolve door positions (`resolve_door_positions`), and finally cut openings using both door positions and wall solids (`cut_openings`). This sequence ensures `walls_with_openings` is generated.  

**Applicability**:  
- **Required Starting Stock**: `assembled_plan`, `metric_mosaic`, `wall_footprints`, `wall_network`, and `split_axes` (from `starting_stock`).  
- **Critical Dependencies**:  
  - `extrude_walls` produces `wall_solids` (required for `cut_openings`).  
  - `resolve_door_positions` generates `door_positions` (required for `cut_openings`).  
- **Terminal Outcome**: `walls_with_openings` is available for publication.  

**Unresolved Cases**:  
- **Alternative Order**: Could `resolve_door_positions` be performed before `extrude_walls`? The evidence does not rule this out, but the observed trajectory prioritizes extruding walls first.  
- **Missing Inputs**: If `wall_solids` or `door_positions` were absent, `cut_openings` would fail, but this scenario is not tested here.  

**Citation**: Trajectory `R19` (FP08) confirms this workflow succeeds with the given starting stock.
