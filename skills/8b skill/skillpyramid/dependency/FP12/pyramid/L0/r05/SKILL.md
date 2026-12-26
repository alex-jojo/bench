---
name: dependency-fp12-r05
description: |
  Provisional Skill: Wall Openings Workflow
---

### Provisional Skill: Wall Openings Workflow  
**Rule**: To produce `walls_with_openings`, first extrude walls (`extrude_walls`) to generate `wall_solids`, then resolve door positions (`resolve_door_positions`) to obtain `door_positions`. These two outputs are required inputs for `cut_openings`, which directly generates the target output. Finally, use `publish` once all dependencies are satisfied.  

**Applicability**:  
- **Established by evidence**: The trajectory (R05) confirms this sequence works for the task "Deliver the walls with all scheduled openings cut." The steps `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish` were executed in order, and the final publication was accepted (`task_success`: true).  
- **Untested possibilities**: Alternative workflows (e.g., using `build_wall_footprints` or `split_intersections` before extruding walls) may exist but are not ruled out here. This sequence is valid but not proven universal.  
- **Excluded possibilities**: Operations like `calibrate_east_sheet` or `stitch_sheets` are irrelevant to this task, as they relate to fragment calibration or assembly, not wall openings.  

**Unresolved cases**:  
- If `door_positions` were missing, `cut_openings` would fail, but this case did not test such a scenario.  
- The role of `wall_network` or `room_boundaries` in this workflow remains unexplored.  

**Caveat**: This skill applies to the specific instance (FP12, R05) and its conditions. Other instances may require additional steps or different orderings.
