---
name: dependency-fp11-r06
description: |
  Skill: Resolving Door Positions Requires Prior Wall Axes Extraction
---

### Skill: Resolving Door Positions Requires Prior Wall Axes Extraction

**Supported Rules:**  
1. **Mandatory Step:** `resolve_door_positions` must be executed **after** `extract_wall_axes` to locate openings in model coordinates.  
   - *Applicability:* Valid when `wall_axes` exists in the inventory and `door_positions` is required as the final output.  
   - *Evidence:* Trajectory R06 failed to call `resolve_door_positions`, leaving `door_positions` ungenerated. The `publish` step rejected the deliverable due to missing output.  

2. **Tool Dependency:** `resolve_door_positions` is the **only tool** producing `door_positions`.  
   - *Applicability:* Confirmed by tool definitions. No alternative pathways exist to generate `door_positions` in this instance.  

**Unresolved Cases:**  
- **Alternative Workflow:** Could `cut_openings` or `weld_endpoints` indirectly enable door positioning?  
  - *Evidence Rules Out:* These tools produce `walls_with_openings` or `wall_network`, not directly linked to `door_positions` without `resolve_door_positions`.  
- **Early Publication:** Is `publish` valid before `resolve_door_positions`?  
  - *Evidence Rules Out:* The terminal `publish` in R06 failed due to missing `door_positions`, confirming the necessity of prior processing.  

**Caveats:**  
- This instance does not establish a universal rule; other workflows might require additional steps (e.g., `extrude_walls` or `split_intersections`).  
- Trajectory R06’s failure does not invalidate tools like `calibrate_mosaic` or `stitch_sheets`, which are valid in other contexts.  

**Provisional Guidance:**  
Always verify `door_positions` availability via `resolve_door_positions` **after** wall axes are extracted. Avoid premature publication without all required outputs.
