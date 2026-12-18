---
name: dependency-fp08-r19
description: |
  Skill: Wall Openings Workflow
---

### Skill: Wall Openings Workflow  
**Supported Rule**: To produce `walls_with_openings`, the sequence `extrude_walls → resolve_door_positions → cut_openings` is required.  
**Applicability**: Valid when `wall_solids` (from `extrude_walls`) and door positions (from `resolve_door_positions`) are available.  
**Unresolved Cases**:  
- **Alternative Path**: Could `cut_openings` operate without `resolve_door_positions` if openings are pre-defined?  
- **Dependency Gaps**: If `wall_solids` is missing, `cut_openings` fails (observed in R19).  
**Evidence**: Trajectory R19 confirms success via this sequence, but no other paths are tested.  
**Excluded Possibility**: `stitch_sheets` or `calibrate_*` tools are irrelevant here, as the workflow bypasses fragment registration/metric calibration.  

**Caveat**: This sequence works for FP08 but may vary in other instances.
