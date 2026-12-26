---
name: dependency-fp12-r18
description: |
  Provisional Skill: Wall Openings Workflow
---

### Provisional Skill: Wall Openings Workflow  
**Rule**: To deliver *walls_with_openings*, first build wall footprints (`build_wall_footprints`), extrude walls into solids (`extrude_walls`), resolve door positions (`resolve_door_positions`), then cut openings (`cut_openings`). This sequence is required when starting stock includes `wall_network` and `wall_axes` but not `walls_with_openings`.  

**Applicability**:  
- **Supported by**: Trajectory R18 (FP12) shows this exact sequence achieving success.  
- **Observations**:  
  - `build_wall_footprints` and `extrude_walls` generate prerequisites for `cut_openings`.  
  - `resolve_door_positions` depends on prior wall solids and door data.  
  - `cut_openings` requires both `wall_solids` and `door_positions` (steps 2 and 3).  

**Unresolved Cases**:  
- **Untested possibility**: Could `resolve_door_positions` be deferred if door data is implicitly derived from `assembled_plan`?  
- **Evidence rules out**: Trajectory R12 (if exists) would show failure without explicit `resolve_door_positions` prior to `cut_openings`.  

**Alternative Explanations**:  
- Starting stock may include `wall_network` (from `weld_endpoints`), but `cut_openings` still requires explicit door positioning.  
- `metric_mosaic` and `assembled_plan` in starting stock do not obviate the need for sequential wall processing.  

**Caveat**: A single successful trajectory does not confirm this sequence is universally optimal; other orders may work under different constraints.
