---
name: dependency-fp10-r05
description: |
  Provisional Skill: Wall Openings Workflow
---

### Provisional Skill: Wall Openings Workflow  
**Rule**: To produce `walls_with_openings`, the sequence `build_wall_footprints → extrude_walls → cut_openings` is required, assuming `door_positions` and `wall_network` are already available in the starting inventory.  

**Applicability**:  
- **Tested**: The trajectory confirms this sequence works when starting stock includes `door_positions`, `assembled_plan`, `metric_mosaic`, and `wall_network`.  
- **Unresolved**: If `wall_network` is absent, alternative steps (e.g., `weld_endpoints`) might be needed, but this case does not test such scenarios.  

**Observations**:  
- `build_wall_footprints` (step 1) and `extrude_walls` (step 2) generate intermediate outputs (`wall_footprints`, `wall_solids`) critical for `cut_openings` (step 3).  
- `door_positions` (from starting stock) directly feeds into `cut_openings`, validating its pre-existence.  
- The final `publish` action succeeds, confirming the workflow meets the target output `walls_with_openings`.  

**Alternative Explanations**:  
- If `wall_network` were missing, `build_wall_footprints` might not be strictly necessary, but this case relies on its presence.  
- Skipping `extrude_walls` would fail, as `cut_openings` requires `wall_solids` (not `wall_network` or `wall_footprints`).  

**Citation**: Trajectory `R05` (FP10) demonstrates this workflow’s validity under the given conditions.
