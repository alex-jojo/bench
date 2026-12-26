---
name: dependency-fp07-r11
description: |
  Skill: Door Position Resolution Dependency
---

### Skill: Door Position Resolution Dependency  
**Supported Rule**: Resolving door positions (`resolve_door_positions`) requires the intermediate output `walls_with_openings`, which is produced by `cut_openings`. This step was missing in trajectory R11, leading to a failed candidate.  
**Applicability**: This rule applies when the target output `door_positions` is required, and the inventory lacks `walls_with_openings`.  
**Unresolved Cases**:  
- The trajectory omitted `cut_openings`, but earlier steps (e.g., `extrude_walls` or `build_wall_footprints`) might also be prerequisites for `walls_with_openings`.  
- The failure in R11 could stem from missing prior steps (e.g., wall extrusion) rather than just `cut_openings`.  
**Evidence**:  
- Trajectory R11’s `resolve_door_positions` step failed due to absence of `walls_with_openings` (observed in step 6).  
- All prior steps (calibration, stitching, axis extraction, etc.) succeeded, ruling out irreparable errors in earlier operations.  
**Alternative Explanations**:  
- `walls_with_openings` might depend on `wall_solids` (from `extrude_walls`), which was not in the starting stock or processed.  
- The `source_sheets` and `west_metric` might require additional processing (e.g., `build_wall_footprints`) before `cut_openings`.  

This skill highlights the dependency chain but does not confirm all prerequisites, as the trajectory did not test them.
