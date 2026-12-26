---
name: dependency-fp07-r05
description: |
  Provisional Skill: Wall Openings Require Extrusion and Door Resolution
---

### Provisional Skill: Wall Openings Require Extrusion and Door Resolution  
**Applicability**: When the target deliverable is `walls_with_openings`, the sequence must include `extrude_walls` to generate `wall_solids`, followed by `resolve_door_positions` to determine openings, and finally `cut_openings` to produce the required output.  

**Observations**:  
- The trajectory failed at `trace_rooms` (step 7), which was unnecessary for the deliverable `walls_with_openings`.  
- The missing steps `extrude_walls` and `cut_openings` were not executed, leaving the required output unproduced.  
- `trace_rooms` was incorrectly applied, suggesting an untested possibility that room boundaries are prerequisite for openings. However, the evidence rules out this dependency for the current task.  

**Unresolved Cases**:  
- The role of `trace_rooms` in other workflows (e.g., room-based designs) remains untested.  
- Alternative paths (e.g., using `build_wall_footprints` instead of `stitch_sheets`) could yield different outcomes but are not validated here.  

**Citation**: Trajectory `R05` (FP07) demonstrates that skipping `extrude_walls` and `cut_openings` prevents achieving the target, while `trace_rooms` is irrelevant to the deliverable.
