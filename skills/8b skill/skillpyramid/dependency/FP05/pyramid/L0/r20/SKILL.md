---
name: dependency-fp05-r20
description: |
  Provisional Skill: Wall Openings Workflow
---

### Provisional Skill: Wall Openings Workflow  
**Supported Rule**: To produce `walls_with_openings`, the sequence `build_wall_footprints` → `extrude_walls` → `cut_openings` is required. This chain leverages existing inputs like `door_positions` (for openings) and `wall_network` (for wall structure) from the starting stock.  

**Applicability**: Valid when the starting inventory includes `assembled_plan`, `door_positions`, `split_axes`, `wall_network`, and `wall_axes` (as in this instance). The workflow assumes wall footprints and solids are foundational to openings.  

**Unresolved Cases**:  
- **Alternative Path**: Could `cut_openings` bypass `extrude_walls` if wall solids are derived differently? The evidence rules this out here, as `wall_solids` is explicitly generated.  
- **Missing Inputs**: If `door_positions` were absent, this sequence would fail, but the starting stock includes it.  

**Citation**: Trajectory `R20` confirms success with this sequence, but does not generalize to all scenarios (e.g., cases without `wall_network`).
