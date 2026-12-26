---
name: dependency-fp05-r01
description: |
  Skill: Door Position Resolution via Sheet Calibration and Wall Network Construction
---

### Skill: Door Position Resolution via Sheet Calibration and Wall Network Construction  
**Applicability**: When the target output is `door_positions` and the starting inventory includes `east_metric` and `source_sheets`, this sequence ensures the required deliverable.  
**Supported Rules**:  
1. **Calibrate both fragments**: `calibrate_west_sheet` produces `west_metric`, which is required to stitch sheets into `assembled_plan`.  
2. **Sheet stitching**: `stitch_sheets` combines `east_metric` and `west_metric` into `assembled_plan`, enabling subsequent wall analysis.  
3. **Wall network construction**: [reuse skill: construct-wall-network | when: assembled_plan is available | provides: wall_network]  
4. **Door position resolution**: `resolve_door_positions` maps openings using the completed `wall_network`.  
**Tested Validity**:  
- The trajectory confirms that this sequence produces `door_positions` (step 4) and achieves publication acceptance (step 5).  
- **Ruled Out**: Alternative paths omitting `stitch_sheets` or `construct-wall-network` would lack the `assembled_plan` or `wall_network` dependencies, failing to resolve door positions.  
**Unresolved Cases**:  
- If `source_sheets` were absent, calibrating fragments alone might insufficiently align data.  
- If `resolve_door_positions` fails, untested causes could include missing `door_positions` inputs or conflicting geometries.  

**Citation**: Trajectory R01 (FP05) validates this sequence as successful.
