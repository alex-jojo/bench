---
name: dependency-fp09-r17
description: |
  Skill: **Provisional Rule for Walls with Openings**
---

### Skill: **Provisional Rule for Walls with Openings**  
**Supported Rule**: To produce `walls_with_openings`, the sequence **extrude_walls → resolve_door_positions → cut_openings** is required.  
**Applicability**: This rule applies when the target deliverable is `walls_with_openings` and the inventory lacks this output.  
**Unresolved Cases**:  
- **Untested Possibility**: Could `cut_openings` operate on non-solid walls (e.g., footprints)? The evidence rules this out, as `cut_openings` requires `wall_solids` (produced by `extrude_walls`).  
- **Alternative Explanation**: If `door_positions` are derived from `room_boundaries` (via `trace_rooms`), could that bypass `resolve_door_positions`? The trajectory does not include `trace_rooms`, so this remains untested.  

**Observations**:  
- Trajectory R17 failed to produce `walls_with_openings` because it skipped `extrude_walls` and `resolve_door_positions`, relying on `wall_axes` alone.  
- The `publish` step was invalid due to missing prerequisites, confirming that `walls_with_openings` is a mandatory artifact for submission.  

**Citation**: Trajectory R17 (step 4) rejected publication due to absence of `walls_with_openings`, validating the necessity of the full sequence.
