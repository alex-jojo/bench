---
name: dependency-fp07-r06
description: |
  Provisional Skill: Wall Openings Workflow
---

### Provisional Skill: Wall Openings Workflow  
**Supported Rule**: To deliver walls with scheduled openings, the sequence **split_intersections → weld_endpoints → build_wall_footprints → extrude_walls → trace_rooms → resolve_door_positions → cut_openings** is required. This chain ensures wall networks are formed, solids are generated, and openings are precisely located before cutting.  

**Observations**:  
- The trajectory successfully produced `walls_with_openings` by following this sequence, confirming the interdependency of steps (e.g., `split_intersections` and `weld_endpoints` form the `wall_network`, which is prerequisite for `build_wall_footprints`).  
- The starting stock included `assembled_plan` and calibration outputs (`east_metric`, `west_metric`), which were used to align fragments before processing.  

**Untested Possibility**:  
- Alternative ordering of `trace_rooms` and `resolve_door_positions` might be viable in other cases, but this instance adheres to the shown sequence.  

**Evidence Rules Out**:  
- Skipping `resolve_door_positions` would prevent accurate opening placement, as seen in the trajectory’s success relying on this step.  
- Reusing unprocessed outputs (e.g., `wall_axes` without `split_intersections`) is invalid, as the trajectory’s failure to include such steps would void the candidate.  

**Preserved Alternative**:  
- If `room_boundaries` or `door_positions` are absent, `cut_openings` might fail, but this instance’s success confirms their necessity.  

**Applicability**: Valid for workflows requiring calibrated fragments, wall networks, and precise opening placement. Not universally applicable without calibration or network formation steps.
