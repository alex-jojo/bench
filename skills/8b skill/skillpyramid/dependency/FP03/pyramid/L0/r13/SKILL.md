---
name: dependency-fp03-r13
description: |
  Skill: Wall Openings Workflow
---

### Skill: Wall Openings Workflow  
**Supported Rules**:  
- To produce `walls_with_openings`, the sequence **extrude_walls → resolve_door_positions → cut_openings** is required.  
- Calibration (`calibrate_east_sheet`, `calibrate_west_sheet`) and stitching (`stitch_sheets`) are insufficient for generating the required output.  
- The `publish` tool cannot succeed unless `walls_with_openings` is in the inventory.  

**Applicability**:  
This workflow applies when the target deliverable is `walls_with_openings`, and the starting inventory includes `source_sheets` (to enable calibration).  

**Unresolved Cases**:  
- If `wall_solids` or `door_positions` are missing, the workflow fails. This instance confirms that `cut_openings` cannot proceed without these prerequisites.  
- Alternative paths (e.g., using `wall_network` or `room_boundaries`) were not tested here.  

**Citations**:  
- **Trajectory R13** (FP03) demonstrates that `publish` failed due to absence of `walls_with_openings`, ruling out reliance on earlier steps like `stitch_sheets`.  
- The missing steps (`extrude_walls`, `resolve_door_positions`, `cut_openings`) are inferred as necessary based on tool dependencies.
