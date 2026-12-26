---
name: dependency-fp12-r13
description: |
  Provisional Skill: Wall Model Assembly with Openings
---

### Provisional Skill: Wall Model Assembly with Openings

**Supported Rule**:  
To deliver walls with scheduled openings cut, perform the sequence:  
1. `build_wall_footprints` → 2. `extrude_walls` → 3. `resolve_door_positions` → 4. `cut_openings` → 5. `publish`.  

**Applicability**:  
- **Observations**: In trajectory R13, this sequence completed the required output `walls_with_openings` with 4 processing steps and 1 submission, achieving `task_success`. The starting inventory included preprocessed data (`assembled_plan`, `wall_network`, etc.), so no calibration or stitching steps were needed.  
- **Dependencies**: `extrude_walls` requires `wall_footprints` (produced by step 1). `cut_openings` requires `wall_solids` (from step 2) and `door_positions` (from step 3).  

**Unresolved Cases**:  
- **Untested Possibility**: Could `resolve_door_positions` be reordered with `extrude_walls`? The evidence does not rule this out.  
- **Alternative Explanations**: The starting inventory might have included `wall_solids` or `door_positions` implicitly, but the trajectory explicitly shows their production.  

**Evidence Rules Out**:  
- Calibration steps (`calibrate_east_sheet`, `calibrate_west_sheet`, `calibrate_mosaic`) were unnecessary here, as the starting stock already included `metric_mosaic` and `assembled_plan`.  

**Note**: This rule applies to this instance but cannot be generalized as an "always" rule without further testing.
