---
name: dependency-fp04-r17
description: |
  Skill: Wall Openings Require Explicit Cutting
---

### Skill: Wall Openings Require Explicit Cutting  
**Applicability**: When the target deliverable is `walls_with_openings`, ensure `cut_openings` is executed after `extrude_walls`.  
**Observations**:  
- Trajectory R17 failed to produce `walls_with_openings` because `cut_openings` was omitted, despite completing steps like `extrude_walls` and `build_wall_footprints`.  
- The process score stagnated at 0.66 after step 7, indicating missing required operations.  
- Publication was rejected due to absence of `walls_with_openings` in the inventory.  

**Unresolved Cases**:  
- Could `resolve_door_positions` or `stitch_sheets` indirectly enable openings? No evidence supports this; `cut_openings` explicitly produces the required output.  
- Is `walls_with_openings` contingent on prior calibration steps (e.g., `calibrate_east_sheet`)? The trajectory’s success without them suggests independence.  

**Rule**:  
If `extrude_walls` is completed but `walls_with_openings` is missing, `cut_openings` must be invoked next. This step is not inferable from earlier outputs like `wall_solids` or `wall_network`.  

**Citation**: Trajectory R17 (FP04) confirms failure without `cut_openings`, while other steps (e.g., `trace_rooms`, `build_floor_slabs`) are unrelated to openings.
