---
name: dependency-fp08-r18
description: |
  Skill: Wall Openings Require Door Position Resolution
---

### Skill: Wall Openings Require Door Position Resolution  
**Supported Rules**:  
- **Mandatory Sequence**: `extrude_walls` → `resolve_door_positions` → `cut_openings` is required to produce `walls_with_openings`, a critical component of `complete_model`.  
- **Dependency Check**: The absence of `door_positions` (produced by `resolve_door_positions`) invalidates the possibility of directly creating `walls_with_openings` from `wall_solids` alone.  

**Applicability**:  
- **Valid in this instance**: The trajectory failed to execute `resolve_door_positions` or `cut_openings`, leaving `walls_with_openings` uncreated. This rules out the possibility of completing `complete_model` without these steps.  
- **Unresolved Cases**: If `door_positions` were already available (e.g., from prior steps not recorded), `cut_openings` might be optional. However, the evidence here shows these steps were omitted, making their inclusion a provisional necessity.  

**Observations**:  
- **Trajectory R18** (ID: FP08) confirms `wall_solids` was produced but `walls_with_openings` was not, leading to `publish` rejection.  
- **Excluded Alternative**: The workflow does not support generating `walls_with_openings` from `wall_solids` without `door_positions`.  

**Caveat**: This rule applies to cases where door openings are scheduled. If no openings exist, `resolve_door_positions` and `cut_openings` may be skipped.
